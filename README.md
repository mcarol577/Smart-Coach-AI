# Smart Coach AI

## Project Overview

Smart Coach AI is a decision support assistant designed to help youth soccer coaches create personalized practice plans, select drills, and make informed coaching decisions using Retrieval-Augmented Generation (RAG).

## Why I Created Smart Coach

As a youth soccer coach myself, I know how much time can go into planning a practice. Finding activities that are age appropriate, keep players engaged, and work with the number of players and coaches available can be challenging.

I wanted to create something that could simplify that process while still allowing coaches to use their own knowledge and experience when making decisions.

## How It Works

Smart Coach uses a collection of nine soccer coaching documents containing 555 pages of coaching information, player development guidelines, practice plans, and drills.

The documents were uploaded into a vector store using Microsoft Foundry's File Search tool. Azure manages the document processing, chunking, embedding, and indexing.

When a coach asks a question, the agent can retrieve relevant information from the uploaded documents and use it to generate a response that considers the team's individual needs.

## Features

- Personalized soccer practice plans
- Age-appropriate drill recommendations
- Comparison of training methods and their trade-offs
- Decision support and recommendations
- Source citations
- Multi-turn conversations
- Adjustments to existing practice plans
- Decision summaries upon request

## Technologies Used

- Python
- Microsoft Azure AI Foundry
- GPT-5-mini
- Azure File Search
- Vector Storage
- Azure AI Projects SDK

## Project Files

- SmartCoachAI.py – I used Python to connect to my existing Azure agent and modified the original sample code to allow users to ask questions, continue conversations, and view the sources used in each response.
- SmartCoachAI.yaml – Contains the instructions I created for Smart Coach, the model I used, and the file search configuration.
- requirements.txt – Includes the Python libraries needed to run the program.

## Example Questions

Some of the questions I used to test Smart Coach were:

- I coach a U8 soccer team with 17 players and 3 coaches. My players struggle with passing and tend to bunch up around the ball. Should I prioritize passing drills or small-sided games?
- Can you create a 60-minute practice plan based on your recommendation?
- I coach a U14 soccer team that struggles to regain possession after losing the ball. Should I prioritize defensive pressing or transition drills?

## Running the Program

To install the required libraries:

```bash
pip install -r requirements.txt
```

To run Smart Coach:

```bash
python SmartCoachAI.py
```

Since I built Smart Coach using Microsoft Foundry, access to the Azure project is required to run the program. My Azure credentials and the original coaching documents are not included in this repository.

## Limitations

One thing I noticed while testing Smart Coach was that asking the same question more than once didn't always result in the same recommendation. I also noticed that the agent would occasionally reference drills intended for older players when asked about younger age groups.

As a coach, I also know that a practice rarely goes exactly as planned. Players show up late, someone forgets their soccer ball, or an activity that sounded great on paper just isn't working. Smart Coach can help with the planning and decision-making process, but there will always be situations where a coach needs to rely on their own experience and judgment.

## Future Improvements

I'd like to continue adding coaching resources for different age groups and improve how Smart Coach selects activities based on player age and ability.

One feature I would personally love to add is the ability to save previous practice plans and track which drills have already been used. This would allow coaches to build on skills from previous weeks and introduce new activities without having to start from scratch every time they plan a practice.
