Niskam AI — AI Image Generator

Niskam AI is a lightweight web application that enables users to generate AI-based images from natural language prompts. The application is built using Flask and integrates with Stability AI’s Image Generation API to deliver high-quality results through a simple and intuitive interface.

Overview

The application accepts a text prompt from the user, sends it to the Stability AI API, receives the generated image, and displays it in the browser with an option to download the image. API credentials are securely managed using environment variables.

Features

1.Text-to-image generation using Stability AI
2.Real-time image preview
3.One-click image download
4.Secure API key management via .env
5.Clean, responsive UI
6.Simple and extensible Flask architecture

Technology Stack

1.Backend: Python, Flask
2.Frontend: HTML, Jinja2, CSS, Bootstrap
3.API Integration: Stability AI
4.Configuration Management: python-dotenv

Project Structure
project/
│
├── app.py
├── .env
├── requirements.txt
│
├── templates/
│   ├── base.html
│   └── index.html
│
├── static/
│       └── style.css

Setup and Installation Prerequisites

Python 3.9 or higher
pip package manager

Create and Activate Virtual Environment (Recommended)
python -m venv venv

Windows
venv\Scripts\activate

Linux / macOS
source venv/bin/activate

Install Dependencies
pip install -r requirements.txt

Environment Configuration
Creating the .env File

To securely store API credentials, create a file named .env in the root directory of the project.: .env
Add the following key to the file:

STABILITY_API_KEY=your_api_key_here

The application uses python-dotenv to load environment variables automatically at runtime.

Note: The .env file should never be committed to version control.

Obtaining the Stability AI API Key

Visit the Stability AI platform :  https://platform.stability.ai/

1.Create an account or sign in 
2.Navigate to the API Keys section in the dashboard
3.Generate a new API key
4.Copy the key and paste it into the .env file
5.Running the Application
6.Start the Flask development server:python app.py
7.Open your browser and navigate to:http://127.0.0.1:5000/

Application Workflow

1.User submits a text prompt
2.Flask sends the request to Stability AI
3.The API returns image data
4.The image is encoded and rendered in the browser
5.The user can download the generated image.