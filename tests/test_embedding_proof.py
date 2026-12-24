"""Embedding proof (D13) over the numpy and LanceDB vector stores.

repowise 0.63+ keeps vectors in `.repowise/vectors/manifest.json`; older
indexes keep them under `.repowise/lancedb/`. These tests build both layouts
in tmp_path and check what the proof reads off them and how the runner's gate
treats the result. No network, no repowise builds.
"""

from __future__ import annotations

import json

import pytest

from harness import arms as arm_registry
from harness import session_arms_s2
from harness import swe_qa_runner
from harness.arms import Arm, repowise_vector_proof


def _manifest(tmp_path, **fields):
    """Write `.repowise/vectors/manifest.json` and return the tree."""
    vectors = tmp_path / ".repowise" / "vectors"
    vectors.mkdir(parents=True, exist_ok=True)
    body = {"dim": 1536, "embedder": "openai", "segments": ["seg-0"]}
    body.update(fields)
    (vectors / "manifest.json").write_text(json.dumps(body), encoding="utf-8")
    return tmp_path


def _legacy_dim(tmp_path, text):
    lance = tmp_path / ".repowise" / "lancedb"
    lance.mkdir(parents=True, exist_ok=True)
    (lance / "wiki_pages.vector_dim").write_text(text, encoding="ascii")
    return tmp_path


def _proof(tree):
    return repowise_vector_proof(tree / ".repowise")


class TestNumpyManifest:
    def test_real_embedder(self, tmp_path):
        proof = _proof(_manifest(tmp_path))
        assert proof["index_vector_dim"] == 1536
        assert proof["index_embedder_mock"] is False
        assert proof["index_vector_store"] == "numpy"
        assert proof["index_embedder"] == "openai"

    def test_mock_width_is_mock(self, tmp_path):
        proof = _proof(_manifest(tmp_path, dim=8, embedder="mock"))
        assert proof["index_vector_dim"] == 8
        assert proof["index_embedder_mock"] is True
        assert proof["index_vector_store"] == "numpy"

    def test_sixteen_is_mock_seventeen_is_not(self, tmp_path):
        assert _proof(_manifest(tmp_path, dim=16))["index_embedder_mock"] is True
        assert _proof(_manifest(tmp_path, dim=17))["index_embedder_mock"] is False

    def test_empty_segments_is_unproven(self, tmp_path):
        proof = _proof(_manifest(tmp_path, segments=[]))
        assert proof["index_vector_dim"] is None
        assert proof["index_embedder_mock"] is None
        assert proof["index_vector_store"] == "numpy"

    def test_missing_segments_is_unproven(self, tmp_path):
        tree = _manifest(tmp_path)
        path = tree / ".repowise" / "vectors" / "manifest.json"
        path.write_text(json.dumps({"dim": 1536, "embedder": "openai"}))
        assert _proof(tree)["index_vector_dim"] is None

    @pytest.mark.parametrize("bad", [True, False, 0, -4, "1536", 1536.0, None])
    def test_invalid_dim_is_unproven(self, tmp_path, bad):
        proof = _proof(_manifest(tmp_path, dim=bad))
        assert proof["index_vector_dim"] is None
        assert proof["index_embedder_mock"] is None
        assert proof["index_vector_store"] == "numpy"

    def test_non_string_embedder_is_none(self, tmp_path):
        assert _proof(_manifest(tmp_path, embedder=7))["index_embedder"] is None

    @pytest.mark.parametrize("text", ["{not json", "", "[1, 2]", "null"])
    def test_unreadable_manifest_does_not_raise(self, tmp_path, text):
        tree = _manifest(tmp_path)
        (tree / ".repowise" / "vectors" / "manifest.json").write_text(text)
        proof = _proof(tree)
        assert proof["index_vector_dim"] is None
        assert proof["index_vector_store"] is None

    def test_unreadable_manifest_falls_back_to_legacy(self, tmp_path):
        tree = _legacy_dim(_manifest(tmp_path), "1024\n")
        (tree / ".repowise" / "vectors" / "manifest.json").write_text("{oops")
        proof = _proof(tree)
        assert proof["index_vector_dim"] == 1024
        assert proof["index_vector_store"] == "lancedb"

    def test_manifest_wins_over_lancedb(self, tmp_path):
        tree = _legacy_dim(_manifest(tmp_path, dim=768), "8\n")
        proof = _proof(tree)
        assert proof["index_vector_dim"] == 768
        assert proof["index_embedder_mock"] is False
        assert proof["index_vector_store"] == "numpy"

    def test_empty_manifest_does_not_fall_through_to_lancedb(self, tmp_path):
        tree = _legacy_dim(_manifest(tmp_path, segments=[]), "1536\n")
        proof = _proof(tree)
        assert proof["index_vector_dim"] is None
        assert proof["index_vector_store"] == "numpy"


class TestLegacyAndAbsent:
    def test_vector_dim_file_only(self, tmp_path):
        proof = _proof(_legacy_dim(tmp_path, "1536\n"))
        assert proof["index_vector_dim"] == 1536
        assert proof["index_embedder_mock"] is False
        assert proof["index_vector_store"] == "lancedb"

    def test_vector_dim_file_mock(self, tmp_path):
        proof = _proof(_legacy_dim(tmp_path, "8"))
        assert proof["index_vector_dim"] == 8
        assert proof["index_embedder_mock"] is True

    def test_nothing_present(self, tmp_path):
        proof = _proof(tmp_path)
        assert proof["index_vector_dim"] is None
        assert proof["index_embedder_mock"] is None
        assert proof["index_vector_store"] is None

    def test_empty_repowise_dir(self, tmp_path):
        (tmp_path / ".repowise").mkdir()
        assert _proof(tmp_path)["index_vector_store"] is None

    def test_garbage_vector_dim_file_never_reports_a_width(self, tmp_path):
        proof = _proof(_legacy_dim(tmp_path, "wide"))
        assert proof.get("index_vector_dim") is None
        assert proof["index_vector_store"] == "lancedb"


class TestIndexEmbeddingProof:
    def test_repowise_arm_reads_tree(self, tmp_path):
        proof = arm_registry.index_embedding_proof(Arm(name="repowise_x"),
                                                   _manifest(tmp_path))
        assert proof["index_vector_dim"] == 1536
        assert proof["index_vector_store"] == "numpy"

    def test_non_repowise_arm_returns_empty(self, tmp_path):
        assert arm_registry.index_embedding_proof(Arm(name="serena"),
                                                  _manifest(tmp_path)) == {}


def _arm(command=None, builtin=None, name="repowise_c3"):
    index = {}
    if command is not None:
        index["command"] = command
    if builtin is not None:
        index["builtin"] = builtin
    return Arm(name=name, index=index or None)


def _evidence(dim, mock=None, **extra):
    if mock is None and dim is not None:
        mock = dim <= 16
    return {"index_vector_dim": dim, "index_embedder_mock": mock, **extra}


class TestGate:
    def test_mock_refused_with_d13_message(self):
        evidence = _evidence(8)
        swe_qa_runner._refuse_unproven_embedding(evidence, _arm(), {})
        assert "mock-embedded (vector dim 8)" in evidence["failed"]
        assert "finding D13" in evidence["failed"]

    def test_mock_overwrites_earlier_failure(self):
        evidence = _evidence(8, failed="build exited 1")
        swe_qa_runner._refuse_unproven_embedding(evidence, _arm(), {})
        assert "mock-embedded" in evidence["failed"]

    def test_proven_real_embedder_passes(self):
        evidence = _evidence(1536, index_vector_store="numpy")
        swe_qa_runner._refuse_unproven_embedding(
            evidence, _arm(["repowise", "init", "--embedder", "openai"]), {})
        assert "failed" not in evidence

    def test_unproven_with_real_embedder_refused(self):
        evidence = _evidence(None, index_vector_store="numpy")
        arm = _arm(["repowise", "init", "--embedder", "openai"])
        swe_qa_runner._refuse_unproven_embedding(evidence, arm, {})
        assert evidence["failed"].startswith("index embedding unproven")
        assert "--embedder openai" in evidence["failed"]
        assert "store numpy" in evidence["failed"]
        assert "finding D13" in evidence["failed"]

    def test_unproven_message_names_missing_store_and_probe_error(self):
        evidence = _evidence(None, index_vector_store=None,
                             index_embedder_probe_error="ImportError('x')")
        arm = _arm(["repowise", "--embedder", "openai"])
        swe_qa_runner._refuse_unproven_embedding(evidence, arm, {})
        assert "store not found" in evidence["failed"]
        assert "probe error ImportError('x')" in evidence["failed"]

    def test_unproven_with_mock_embedder_not_refused(self):
        evidence = _evidence(None)
        arm = _arm(["repowise", "init", "--embedder", "mock"])
        swe_qa_runner._refuse_unproven_embedding(evidence, arm, {})
        assert "failed" not in evidence

    def test_unproven_with_mock_embedder_any_case_not_refused(self):
        evidence = _evidence(None)
        arm = _arm(["repowise", "--embedder", "MOCK"])
        swe_qa_runner._refuse_unproven_embedding(evidence, arm, {})
        assert "failed" not in evidence

    def test_unproven_without_embedder_not_refused(self):
        evidence = _evidence(None)
        swe_qa_runner._refuse_unproven_embedding(
            evidence, _arm(["repowise", "init"]), {})
        assert "failed" not in evidence

    def test_trailing_embedder_flag_without_value_not_refused(self):
        evidence = _evidence(None)
        swe_qa_runner._refuse_unproven_embedding(
            evidence, _arm(["repowise", "--embedder"]), {})
        assert "failed" not in evidence

    def test_unproven_preserves_existing_failure(self):
        evidence = _evidence(None, failed="build exited 2")
        arm = _arm(["repowise", "--embedder", "openai"])
        swe_qa_runner._refuse_unproven_embedding(evidence, arm, {})
        assert evidence["failed"] == "build exited 2"

    def test_index_only_arm_exempt(self):
        evidence = _evidence(None)
        arm = _arm(builtin="repowise_legacy_index_only")
        config = {"repowise": {"embedder": "openai"}}
        swe_qa_runner._refuse_unproven_embedding(evidence, arm, config)
        assert "failed" not in evidence

    def test_evidence_without_dim_key_untouched(self):
        evidence = {"rc": 0}
        arm = _arm(["repowise", "--embedder", "openai"])
        swe_qa_runner._refuse_unproven_embedding(evidence, arm, {})
        assert evidence == {"rc": 0}

    def test_legacy_builtin_with_config_embedder_refused(self):
        evidence = _evidence(None)
        config = {"repowise": {"embedder": "openai"}}
        swe_qa_runner._refuse_unproven_embedding(
            evidence, _arm(builtin="repowise_legacy"), config)
        assert evidence["failed"].startswith("index embedding unproven")

    def test_legacy_builtin_without_config_embedder_not_refused(self):
        for config in ({}, {"repowise": {}}, {"repowise": None}):
            evidence = _evidence(None)
            swe_qa_runner._refuse_unproven_embedding(
                evidence, _arm(builtin="repowise_legacy"), config)
            assert "failed" not in evidence

    def test_legacy_builtin_with_mock_config_not_refused(self):
        evidence = _evidence(None)
        config = {"repowise": {"embedder": "mock"}}
        swe_qa_runner._refuse_unproven_embedding(
            evidence, _arm(builtin="repowise_legacy"), config)
        assert "failed" not in evidence

    def test_arm_without_index_not_refused(self):
        evidence = _evidence(None)
        swe_qa_runner._refuse_unproven_embedding(
            evidence, Arm(name="repowise_x"), {"repowise": {"embedder": "openai"}})
        assert "failed" not in evidence

    def test_end_to_end_mock_manifest_refused(self, tmp_path):
        tree = _manifest(tmp_path, dim=8, embedder="mock")
        arm = _arm(["repowise", "--embedder", "openai"])
        evidence = arm_registry.index_embedding_proof(arm, tree)
        swe_qa_runner._refuse_unproven_embedding(evidence, arm, {})
        assert "finding D13" in evidence["failed"]

    def test_end_to_end_real_manifest_accepted(self, tmp_path):
        tree = _manifest(tmp_path)
        arm = _arm(["repowise", "--embedder", "openai"])
        evidence = arm_registry.index_embedding_proof(arm, tree)
        swe_qa_runner._refuse_unproven_embedding(evidence, arm, {})
        assert "failed" not in evidence

    def test_end_to_end_empty_manifest_refused(self, tmp_path):
        tree = _manifest(tmp_path, segments=[])
        arm = _arm(["repowise", "--embedder", "openai"])
        evidence = arm_registry.index_embedding_proof(arm, tree)
        swe_qa_runner._refuse_unproven_embedding(evidence, arm, {})
        assert evidence["failed"].startswith("index embedding unproven")


class TestSessionArmsVectorDim:
    def test_numpy_manifest(self, tmp_path):
        assert session_arms_s2.vector_dim(_manifest(tmp_path)) == 1536

    def test_mock_manifest(self, tmp_path):
        assert session_arms_s2.vector_dim(_manifest(tmp_path, dim=8)) == 8

    def test_empty_segments(self, tmp_path):
        assert session_arms_s2.vector_dim(_manifest(tmp_path, segments=[])) is None

    @pytest.mark.parametrize("bad", [True, 0, -1, "8"])
    def test_invalid_dim(self, tmp_path, bad):
        assert session_arms_s2.vector_dim(_manifest(tmp_path, dim=bad)) is None

    def test_nothing_present(self, tmp_path):
        assert session_arms_s2.vector_dim(tmp_path) is None
