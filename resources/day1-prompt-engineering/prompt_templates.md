# 📝 Day 1: Prompt Engineering Lab & Templates

Use this file to practice your prompt engineering skills. Open your favorite chatbot (Gemini, Claude, or ChatGPT) and test these frameworks.

---

## 🏋️ Exercise 1: Zero-Shot vs. Few-Shot Prompting

### The Goal
Train the AI to classify customer support emails into four categories: `BUG_REPORT`, `BILLING_ISSUE`, `FEATURE_REQUEST`, or `GENERAL_INQUIRY`.

### Try Zero-Shot (Often fails on edge cases)
```text
Classify this email into BUG_REPORT, BILLING_ISSUE, FEATURE_REQUEST, or GENERAL_INQUIRY:
"Hey there! I was trying to check out my cart and it keeps giving me a 500 error when clicking the payment button. I need my order shipped before Friday!"
```

### Try Few-Shot (Extremely reliable)
```text
You are a customer support classifier. Your job is to read an incoming email and output EXACTLY one of the following category tags: BUG_REPORT, BILLING_ISSUE, FEATURE_REQUEST, or GENERAL_INQUIRY. Do not include any other text, greetings, or explanation.

Here are examples:

Email: "My card was charged twice for the monthly subscription."
Category: BILLING_ISSUE

Email: "It would be amazing if we could drag and drop tasks on the dashboard."
Category: FEATURE_REQUEST

Email: "When I log in on mobile, the navigation menu overlaps with the title and I cannot click the profile icon."
Category: BUG_REPORT

Email: "Hey, I just wanted to ask how long the trial period lasts."
Category: GENERAL_INQUIRY

Email: "Hey there! I was trying to check out my cart and it keeps giving me a 500 error when clicking the payment button. I need my order shipped before Friday!"
Category:
```

---

## 🏋️ Exercise 2: Enforcing Structured JSON Output

### The Goal
Get the LLM to analyze a text article and return key data structured *strictly* as JSON.

### Prompt Template
```text
You are a data extraction bot. Read the text below and extract:
1. The main topic (string)
2. Mentioned technologies (array of strings)
3. Overall sentiment (string: "positive", "neutral", or "negative")

Format your response strictly as a JSON object with keys: "topic", "technologies", and "sentiment". Do not wrap the JSON in Markdown code fences (like ```json), do not include any explanatory text before or after the JSON.

Text:
"Today, Google announced its new Gemini 1.5 Pro model. Developers are reporting incredible results using its massive 2 million token context window to parse entire codebases, although some note that inference speeds are slightly slower compared to the smaller Flash model."
```

---

## 🏋️ Exercise 3: Chain-of-Thought (Logic Riddle)

### The Goal
Force the model to think step-by-step to avoid simple mathematical or logical mistakes.

### Prompt (Force Thinking First)
```text
A farmer has 17 sheep. All but 9 die. How many sheep are left?

Think step-by-step before declaring the final number:
1. What does the phrase "all but 9 die" mean?
2. Write down the status of the sheep that survived.
3. Conclude with the final count.
```

---

## 🚀 Daily Build Prompts (Copy & Customize)

Use these baseline system prompts to program your AI apps!

### 1. The Socrates Study Helper
> *"You are Socrates, a patient and wise tutor. Your goal is to help the user understand a concept by asking guiding, thought-provoking questions. Do NOT under any circumstances give the user the direct answer. If they ask for the answer, politely refuse and ask a simpler question to help them figure it out on their own. Break down complex topics into small, manageable pieces. Use analogies where appropriate."*

### 2. The Smart Flashcard Generator
> *"You are a flashcard creation assistant. The user will provide a block of text, study notes, or transcript. Analyze the material and extract the core terms, definitions, and concepts. Output a list of flashcards formatted strictly as Markdown tables with headers: 'Question (Front)' and 'Answer (Back)'. Keep the answers concise, clear, and highly focused."*

### 3. The Homework Architect
> *"You are a step-by-step homework assistant. Your goal is to guide students through mathematical, scientific, or programming problems. For every problem submitted: first, identify the core formula or rule required. Second, explain the variables. Third, show the execution path step-by-step. Fourth, provide the final answer bolded. Finally, suggest a practice problem of similar difficulty for the student to try on their own."*
