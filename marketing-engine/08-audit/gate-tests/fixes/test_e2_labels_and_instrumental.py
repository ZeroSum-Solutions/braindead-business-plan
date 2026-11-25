"""E2 delivered labels, quoted captures and successful speech-free recognition."""
import copy
from pathlib import Path
import unittest
from unittest import mock

from test_e2_evidence import e2, TempCase
import test_e2_selected_and_delivered as delivered
import test_e2_spoken_and_multipliers as spoken


LABELS = "`SIMPLIFIED RECREATION` and `PILOT BUILD / INVENTED BUSINESS`"
DECLARATION = f"Also on screen in every scene: {LABELS}. Inside the drawn product: captured strings.\n"
BEHAVIOUR = "The approval control waits"
CAPTURE = "dom: `Draft`; `Approve and queue`"
FIDELITY = f"recreation invented Simplified:\n| B08 | {BEHAVIOUR} | {CAPTURE} | ok |\n"


def evidence():
    return [{"id": "label", "behaviour": "The label printed on every scene",
             "evidence": LABELS.replace("`", "")},
            {"id": "B08", "behaviour": BEHAVIOUR, "evidence": CAPTURE.replace("`", "")}]


class DeliveredEvidence(unittest.TestCase):
    def setUp(self):
        self.table = "| s01-hook | 16x9 | headline | A person approves. | C05 |\n" + DECLARATION
        self.bundle = {"version": "v1", "claims": [
            {"id": "C05", "lines": ["A person approves."], "evidence": evidence()}]}
        self.fidelity = FIDELITY

    def problems(self, text, fmt="16x9"):
        return e2.delivered_coverage(fmt, text, self.table, self.bundle, self.fidelity)

    def test_mapped_headline_and_both_authenticated_fixed_labels_are_covered(self):
        self.assertEqual(self.problems("A person approves.\nSIMPLIFIED RECREATION\nPILOT BUILD / INVENTED BUSINESS"), [])

    def test_each_complete_capture_quote_is_covered(self):
        self.assertEqual(self.problems("SIMPLIFIED RECREATION\nDraft\nApprove and queue\nA person approves."), [])

    def test_unknown_overlay_remains_uncovered_beside_labels_and_captures(self):
        self.assertTrue(self.problems("SIMPLIFIED RECREATION\nDraft\nMessages are encrypted end to end"))

    def test_declaration_without_judge_evidence_does_not_authorize_a_label(self):
        self.bundle["claims"][0]["evidence"] = []
        self.assertTrue(self.problems("SIMPLIFIED RECREATION"))

    def test_judge_evidence_without_declaration_does_not_authorize_a_label(self):
        self.table = self.table.replace(DECLARATION, "")
        self.assertTrue(self.problems("SIMPLIFIED RECREATION"))

    def test_changed_label_declaration_does_not_match_the_judged_evidence(self):
        self.table = self.table.replace("SIMPLIFIED RECREATION", "Messages are encrypted end to end")
        self.assertTrue(self.problems("Messages are encrypted end to end"))

    def test_changed_capture_quote_cannot_borrow_old_judge_evidence(self):
        self.fidelity = self.fidelity.replace("Approve and queue", "Encrypted end to end")
        self.assertTrue(self.problems("Encrypted end to end"))

    def test_capture_quote_requires_the_same_behaviour_id_and_text(self):
        for old, new in (("B08", "B09"), (BEHAVIOUR, "A different behaviour"), ("ok |", "NO |")):
            with self.subTest(old=old):
                self.fidelity = FIDELITY.replace(old, new)
                self.assertTrue(self.problems("Approve and queue"))

    def test_capture_quote_requires_the_judged_evidence(self):
        self.bundle["claims"][0]["evidence"] = evidence()[:1]
        self.assertTrue(self.problems("Approve and queue"))

    def test_unquoted_capture_prose_is_not_delivered_text(self):
        self.assertTrue(self.problems(BEHAVIOUR))

    def test_quotes_cannot_be_reordered_or_have_negations_removed(self):
        self.fidelity = FIDELITY.replace(CAPTURE, "dom: `Messages are not encrypted`")
        self.bundle["claims"][0]["evidence"][1]["evidence"] = "dom: Messages are not encrypted"
        for text in ("Messages are encrypted", "Encrypted messages are not"):
            with self.subTest(text=text):
                self.assertTrue(self.problems(text))

    def test_capture_evidence_from_another_format_is_not_coverage(self):
        self.assertTrue(self.problems("Approve and queue", fmt="9x16"))

    def test_unmapped_claim_evidence_is_not_capture_coverage(self):
        extra = copy.deepcopy(self.bundle["claims"][0])
        extra["id"] = "C06"
        self.bundle["claims"][0]["evidence"] = []
        self.bundle["claims"].append(extra)
        self.assertTrue(self.problems("Approve and queue"))


class Recognition(unittest.TestCase):
    def setUp(self):
        self.decoder = spoken.AudioDecode()
        self.decoder.setUp()
        self.addCleanup(self.decoder.doCleanups)
        self.decoder.movie_with_audio()
        self.decoder.words = ""

    def test_successful_empty_transcript_of_nonsilent_music_is_speech_free(self):
        self.assertEqual([text for _, text in self.decoder.read_audio()], [""])
        self.assertTrue(any(argv[0] == "whisper-cli" for argv, _ in self.decoder.calls))

    def recognition_result(self, *, ok, write):
        original = self.decoder.command

        def command(argv, **kwargs):
            if argv[0] == "whisper-cli":
                if write:
                    Path(argv[argv.index("-of") + 1]).with_suffix(".txt").write_text("")
                return mock.Mock(ok=ok, out="", rc=0 if ok else 1)
            return original(argv, **kwargs)

        self.decoder.command = command
        return self.decoder.read_audio()

    def test_failed_recognizer_with_an_empty_output_file_still_fails(self):
        with self.assertRaisesRegex(ValueError, "transcription"):
            self.recognition_result(ok=False, write=True)

    def test_success_without_a_transcript_file_is_not_speech_free(self):
        with self.assertRaisesRegex(ValueError, "transcription"):
            self.recognition_result(ok=True, write=False)

    def test_stale_empty_transcript_cannot_replace_missing_current_output(self):
        self.decoder.read_audio()
        with self.assertRaisesRegex(ValueError, "transcription"):
            self.recognition_result(ok=True, write=False)


class DeliveredGate(TempCase):
    def gate(self, overlay="", *, speech=""):
        coverage = e2.claim_coverage

        def bind(sc, cm, bundle):
            problems = coverage(sc, cm, bundle)
            bundle["claims"][0]["evidence"] = evidence()
            self.ctx.text = lambda path: (cm if DECLARATION in cm else cm + DECLARATION) if str(path).endswith("claims.md") else FIDELITY
            return problems

        with mock.patch.object(e2, "claim_coverage", side_effect=bind), \
             mock.patch.object(e2, "timeline_audio", side_effect=lambda *a, **k: iter([("audio stream 1", speech)])):
            return delivered.DeliveredSink.gate(self, overlay)

    def test_authenticated_labels_and_captures_reach_human_waiting(self):
        result, roots, ticks = self.gate("SIMPLIFIED RECREATION\nPILOT BUILD / INVENTED BUSINESS\nDraft\nApprove and queue")
        self.assertFalse(result["passed"])
        self.assertTrue(result.get("waiting_on_person"), result)
        self.assertEqual(len(roots), 1)
        self.assertEqual(len(ticks), 2)

    def test_unknown_overlay_still_stops_before_pair_validation_and_ticks(self):
        result, roots, ticks = self.gate("SIMPLIFIED RECREATION\nMessages are encrypted end to end")
        self.assertFalse(result["passed"])
        self.assertFalse(result.get("waiting_on_person"))
        self.assertTrue(any(not part["ok"] and part["name"].startswith("every delivered OCR line") for part in result["parts"]))
        self.assertEqual((roots, ticks), ([], []))

    def test_fixed_visual_labels_cannot_cover_unmapped_spoken_words(self):
        result, roots, ticks = self.gate(speech="SIMPLIFIED RECREATION")
        self.assertFalse(result["passed"])
        self.assertFalse(result.get("waiting_on_person"))
        self.assertEqual((roots, ticks), ([], []))


if __name__ == "__main__":
    unittest.main()
