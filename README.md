# Hindi Voice-Based Government Scheme Assistant (Agentic AI)

## Overview
This project is a voice-first, agentic AI system that helps users identify and understand
government welfare schemes using the Hindi language.  
The system goes beyond a simple chatbot by demonstrating planning, tool usage,
conversation memory, and failure handling.

The interaction is completely voice-based, covering Speech-to-Text, reasoning,
and Text-to-Speech in a native Indian language.

-----------------------------------------------------------------

## Key Features
- Voice input in Hindi (Speech-to-Text)
- Voice output in Hindi (Text-to-Speech)
- Agentic workflow (Planner–Executor–Evaluator)
- Tool-based execution for eligibility and scheme details
- Conversation memory across multiple turns
- Handling of incomplete or unclear user inputs

-----------------------------------------------------------------

## Supported Language
- Hindi (Non-English, native language)

-----------------------------------------------------------------

## High-Level Architecture
User Voice  
→ Speech-to-Text  
→ Agent Planner  
→ Tool Execution  
→ Evaluator  
→ Memory Update  
→ Text-to-Speech  
→ Voice Response  

-----------------------------------------------------------------
## Tools Implemented
1. **Eligibility Tool**  
   Determines eligible government schemes based on age and income.

2. **Scheme Details Tool**  
   Provides basic information and benefits of a selected scheme.

3. **Application Steps Tool**  
   Provides step-by-step application procedure for the scheme.

-----------------------------------------------------------------
## Project Structure
hindi_voice_ai_agent/
│
├── main.py # Voice loop and agent integration
├── agent.py # Planner–Executor–Evaluator logic
├── tools.py # Eligibility, scheme details, steps
├── memory.py # Conversation memory
├── requirements.txt
└── README.md

-----------------------------------------------------------------
## How to Run

### Step 1: Install dependencies
```bash
pip install -r requirements.txt

### Step 2: Install dependencies

python main.py

## Example Interaction

User (voice):
"मेरी उम्र 25 है"

AI (voice):
"आपकी उम्र 25 वर्ष दर्ज कर ली गई है"

User (voice):
"मेरी आय दो लाख है"

AI (voice):
"आप प्रधानमंत्री आवास योजना और आयुष्मान भारत योजना के लिए पात्र हैं"

Failure Handling
Handles unclear or partial speech inputs

Asks follow-up questions when information is missing

Normalizes Hindi numeric phrases such as "दो लाख"

## Evaluation Notes

This project demonstrates:

A voice-first AI system

Native language interaction

Agentic reasoning and planning

Tool usage for decision-making

Memory-based multi-turn conversation flow

Author
Aniket Mishra





