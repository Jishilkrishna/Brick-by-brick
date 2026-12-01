from pathlib import Path
from reportlab.lib.pagesizes import LETTER
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, KeepTogether
from xml.sax.saxutils import escape

sections = [
    ("Q1. Communication", "Communication is a two-way exchange aimed at shared understanding. A sender expresses an idea in words, gestures, or images and chooses a channel, such as conversation, email, or report. The receiver interprets it, but noise, unfamiliar terms, weak connections, or assumptions can distort meaning. Feedback helps confirm understanding. At work, spoken, written, non-verbal, and visual communication all matter. Clear messages help teams coordinate, reduce rework, raise concerns, and make better decisions. Listening and simple explanations build trust."),
    ("Q2. Vocabulary", "Vocabulary grows through reading, noticing word use, and practice. Choose language that suits the audience and purpose. Words form in several ways: affixes change roots, compounds join words, clipping shortens them, and blends combine parts. 'Database,' 'app,' and 'webinar' are examples. Words may shift grammatical roles, and acronyms use initial letters. Recognizing word parts helps readers infer meanings. Synonyms offer choices with different levels of formality; antonyms clarify contrasts. These tools make communication clearer, precise, and less repetitive."),
    ("Q3. Grammar and reporting speech", "Active voice names who acts: 'The developer fixed the issue.' Passive voice emphasizes what receives the action: 'The issue was fixed.' Choose based on your point; passive voice also suits cases where the actor is unknown. Direct speech quotes exact words. Indirect speech reports meaning and may adjust pronouns, tense, or time references. Clear writing relies on subject-verb agreement, consistent tense, and punctuation. Revising run-ons, dangling modifiers, and commonly confused words makes messages easier to follow."),
    ("Q4. Effective sentences", "Effective sentences express one clear point in a natural order. Keep related words together and remove extra phrasing. Vary sentence length, and place important information where readers will notice it. Avoid vague pronouns, jargon, and double negatives. Parallel wording makes lists easier to scan; punctuation shows how ideas connect. Reading aloud can reveal awkward phrasing. These habits help colleagues understand instructions, clients follow proposals, and teams make confident decisions."),
    ("Q5. Job applications", "A cover letter connects relevant experience to a role; it should add to, not repeat, the resume. Name the position, explain your interest, and give examples that match the employer's needs. Close by thanking the reader. Keep the resume readable, with familiar headings, a simple layout, and accurate keywords. A current LinkedIn profile and project links add context. For interview questions, STAR - Situation, Task, Action, Result - organizes an example and shows your accomplishment."),
    ("Q6. Visual aids", "Slides, charts, diagrams, prototypes, and videos can make presentations easier to understand and remember. A chart shows a trend; a workflow diagram explains system connections. Visuals should support the speaker, not replace the explanation with paragraphs. Use readable text, clear labels, open space, and contrasting colors. Give each slide one purpose and remove distractions. Rehearse to check timing and identify visuals needing explanation. Useful graphics hold attention, clarify information, and help audiences recall key points."),
]

out = Path(__file__).parent / "output" / "pdf" / "communication_and_writing_revised.pdf"
out.parent.mkdir(parents=True, exist_ok=True)
styles = getSampleStyleSheet()
title_style = ParagraphStyle("DocTitle", parent=styles["Title"], fontName="Helvetica-Bold", fontSize=18, leading=23, alignment=TA_LEFT, spaceAfter=12, textColor="#18324B")
head_style = ParagraphStyle("SectionHead", parent=styles["Heading2"], fontName="Helvetica-Bold", fontSize=11.5, leading=15, spaceBefore=8, spaceAfter=4, textColor="#245B73", keepWithNext=True)
body_style = ParagraphStyle("BodyText2", parent=styles["BodyText"], fontName="Helvetica", fontSize=9.4, leading=12.4, spaceAfter=3, alignment=TA_LEFT)

doc = SimpleDocTemplate(str(out), pagesize=LETTER, rightMargin=0.78*inch, leftMargin=0.78*inch, topMargin=0.55*inch, bottomMargin=0.55*inch, title="Revised Communication and Writing Content")
story = [Paragraph("Communication and Writing Skills", title_style), Paragraph("Revised concise responses", body_style), Spacer(1, 4)]
for heading, body in sections:
    story.append(KeepTogether([Paragraph(escape(heading), head_style), Paragraph(escape(body), body_style)]))
doc.build(story)

import re
word_count = len(re.findall(r"\b[\w’'-]+\b", " ".join([h + " " + b for h, b in sections])))
print(f"Created {out}\nWord count: {word_count}")
