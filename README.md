
# NEXORA AI — Marketing Agency

## Project Overview

NEXORA AI is an intelligent multi-agent marketing
agency that automates marketing campaign development
through eight specialized AI agents.

## Features

- Eight specialized AI agents
- Real-time AI-generated marketing strategies
- Sequential agent-to-agent communication
- Personalized marketing campaigns
- Interactive web dashboard
- SQLite database integration
- Campaign history
- Downloadable marketing reports
- Automatic API error recovery
- Exponential backoff retry mechanism

## AI Agents

1. Agency Manager
2. Market Researcher
3. Audience Analyst
4. Marketing Strategist
5. Content Creator
6. Copywriter
7. Social Media Manager
8. Performance Analyst

## Technologies

- Python 3.11
- Streamlit
- Google Gemini API
- SQLite
- GitHub

## Installation

Install the required dependencies:

    pip install -r requirements.txt

Create a .env file containing:

    GEMINI_API_KEY=your_api_key
    GEMINI_MODEL=gemini-3.5-flash-lite

Run the application:

    streamlit run app.py

## System Architecture

User Input
    -> Agency Manager
    -> Market Researcher
    -> Audience Analyst
    -> Marketing Strategist
    -> Content Creator
    -> Copywriter
    -> Social Media Manager
    -> Performance Analyst
    -> SQLite Database
    -> Final Marketing Report

## Limitations

Market research is AI-generated rather than verified
live internet research.

Performance metrics are recommendations rather than
actual advertising results.

API availability depends on Google's service limits.

## Developer

Amala Elsa Joseph

Professional Bachelor in Information Systems
Riga Nordic University

## Project Type

Individual Academic Project — 2026
