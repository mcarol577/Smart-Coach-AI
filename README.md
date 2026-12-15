# Smart Coach AI

## Project Overview

Smart Coach AI is a decision support assistant designed to help youth soccer coaches create personalized practice plans, select drills, and make informed coaching decisions using Retrieval-Augmented Generation (RAG).

## Why I Created Smart Coach

The idea for Smart Coach came from my own experience coaching youth soccer. I currently coach a U8 team with 17 players and three coaches, and although all of the players fall within the same age group, their skill levels vary quite a bit. One of the challenges I face when planning practices is finding activities that will benefit the players who are still learning the basics while keeping the more experienced players challenged and engaged. I originally created Smart Coach to help with practice planning, but for the second phase of this project I wanted to expand on its ability to help coaches make decisions. There are plenty of soccer drills available online, but knowing which ones would be most beneficial for your team and why is where I felt Smart Coach could be particularly useful.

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

## Limitations and Possible Improvements
Even after 28 revisions to my instructions, I still ran into a few issues. I could ask Smart Coach the same question twice and get two different recommendations. At one point I was looking through the sources it provided for my U8 team and noticed one of them was intended for U13 players. In hindsight, I probably should have separated some of the documents by age group before uploading them. One thing I would love to add to Smart Coach is the ability to follow a team throughout an entire season. Right now, I have to reintroduce my team every time I start a new conversation. It would be nice to come home after a game, discuss how the kids played and have Smart Coach make suggestions for our next practice based on our progress throughout the season.

