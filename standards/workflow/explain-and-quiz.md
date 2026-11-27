# Explain and quiz

Use this workflow when the learner asks for it or their project has explicitly chosen post-task learning. Finish the development task and report what changed, what was verified and any limitations before offering the lesson.

## Offer a question

Choose a decision from the actual change. Use the relevant standard and a small example from the work, such as the import that caused a cycle or the test that revealed it. If the learner supplied a local standards checkout and it already contains `learning-progress.local.md`, consult the entries relevant to that topic.

Use the host's question picker when available. Offer the concrete question alongside an explicit “Skip” option. In a text-only session, give the same choice in chat. Wait for the learner's selection. A skip or an unanswered proposal ends the debrief without a progress entry.

## Explain and check understanding

Explain the selected decision briefly using the completed work. Ask one follow-up that changes a condition or asks the learner to predict an outcome. Give them a chance to answer in their own words. For example, after explaining that an import checker builds the whole module graph before filtering findings, ask what it might miss if it read just the changed file. Explain any gap revealed by their answer.

## Record the evidence

Choose the relevant stack's long-lived local standards checkout from a path explicitly supplied by the learner or the project's existing selection. A plugin identifier alone does not identify a local checkout. When the path is unknown, finish the teaching exchange and ask for the checkout if the learner wants the answer saved. Use that checkout for the record. Keep the consuming project's source tree and installed plugin cache out of the write path.

When an answer adds to or changes the existing record, record a short observation of what it established. A narrower or partly correct answer warrants a correspondingly narrow observation. The learner's most recent correction takes precedence if an entry overstates their understanding. Omit raw answers, project-specific identifiers and details that would reveal the work. For a mixed-stack task, place each observation with its subject.

The bundled helper takes the explicit checkout path. It verifies Git's local exclude, preserves earlier entries and prints the path to the Markdown file. Run it with Python 3.10 or later and `--record`, passing one observation as plain text on standard input. An explanation, an unanswered question or completing the development task supplies no evidence to record. [Progress helper](../../scripts/learning_progress.py)
