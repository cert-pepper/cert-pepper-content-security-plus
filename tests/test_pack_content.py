from cert_pepper.ingestion.acronyms import parse_acronyms
from cert_pepper.ingestion.exam_yaml import parse_exam_yaml
from cert_pepper.ingestion.flashcards import parse_flashcards
from cert_pepper.ingestion.questions import parse_all_questions
from cert_pepper_content_security_plus import get_content_root


def test_pack_content_exists_and_parses():
    root = get_content_root()

    assert root.exists()
    assert (root / "exam.yaml").exists()
    assert (root / "practice-questions").exists()
    assert (root / "flashcards" / "key-concepts.md").exists()
    assert (root / "acronyms.md").exists()

    exam = parse_exam_yaml(root / "exam.yaml")
    questions = parse_all_questions(root / "practice-questions")
    flashcards = parse_flashcards(root / "flashcards" / "key-concepts.md")
    acronyms = parse_acronyms(root / "acronyms.md")

    assert exam.name
    assert len(questions) == 228
    assert len(flashcards) == 135
    assert len(acronyms) == 247
