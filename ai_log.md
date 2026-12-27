# AI log

Name: Fatima Tul Zahra
AI assistant used: Claude.

## 1. Building the solution
Prompt: "yar is assignment ko solve kardo or mujhy ready dy do jo bhi cheez submission main deny mainy wo mujhy day do jaldi" (assignment PDF attached).
AI gave: pipeline, documents, questions, evaluation script, tests, report.
Wrong or missing: see entries 2 to 5. The documents are AI-written study notes.
Changed: each result was checked by running the code.

## 2. Embedding adapter crashed
AI gave: ONNX adapter calling tokenizer.enable_truncation.
Wrong: the installed tokenizers 1.0.1 has no such method, so evaluate.py crashed.
Changed: installed tokenizers below 0.23 and reran. The default sentence-transformers path was not run.

## 3. First tests rejected as too weak
AI gave: 10 tests with 95% line coverage.
Wrong: 43 of 128 mutants survived (for example >= changed to >). Coverage hid weak assertions.
Changed: rejected as final; rewrote with exact values and recording fakes.

## 4. Fake embedder ignored its input
AI gave: fake_embed returning a constant without recording the text.
Wrong: embed(None) mutants survived.
Changed: FakeEmbed records every call and tests assert on it.

## 5. Loose prompt assertion
AI gave: checks that the question and chunk appear somewhere in the prompt.
Wrong: changes to the instruction text and separators survived.
Changed: compare the whole prompt string.
