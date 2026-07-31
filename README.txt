==================================================
              CHATBOT PROJECT - README
==================================================

This file provides instructions on how to set up, activate the virtual environment, install requirements, configure the Google API, and run the Chatbot project.

--------------------------------------------------
1. PREREQUISITES
--------------------------------------------------
* Python 3.11 or higher installed on your system.
* Make sure Python is added to your system PATH.
* A valid Google API Key (for Gemini/Google AI services used in the project).

--------------------------------------------------
2. SETTING UP THE VIRTUAL ENVIRONMENT & ENVIRONMENT ACTIVATION
--------------------------------------------------
The project contains a pre-configured virtual environment folder named `myenv`. 

To activate the virtual environment on Windows (Command Prompt / PowerShell), navigate to the project directory (`chatbot_project`) and run:

    .\myenv\Scripts\activate

Once activated, your terminal prompt will change to show `(myenv)`, indicating that you are working inside the isolated Python environment.

--------------------------------------------------
3. INSTALLING REQUIREMENTS / DEPENDENCIES
--------------------------------------------------
If you need to install or update dependencies while the virtual environment is active, run:

    pip install -r requirements.txt

*(Note: Ensure that libraries required for Google API integration, such as `google-generativeai` or relevant SDKs, are installed.)*

--------------------------------------------------
4. GOOGLE API CONFIGURATION
--------------------------------------------------
This chatbot integrates the **Google API** (handled in `brain.py` or configuration files) to power its intelligent responses and AI capabilities.

* **API Key Setup:** 
  Make sure your Google API Key is correctly configured. You can set it up as an environment variable in your system or project terminal before running the app:
  
  On Windows (Command Prompt):
      set GOOGLE_API_KEY="your_api_key_here"

  On Windows (PowerShell):
      $env:GOOGLE_API_KEY="your_api_key_here"

--------------------------------------------------
5. RUNNING THE PROJECT
--------------------------------------------------
You can run either the desktop application version or the web/app version depending on your preference:

* To run the Desktop Chatbot interface:
    python Chatbot_desktop.py

* To run the Web application version:
    python app.py

--------------------------------------------------
6. PROJECT STRUCTURE OVERVIEW
--------------------------------------------------
* `app.py`: Web application entry point.
* `Chatbot_desktop.py`: Desktop application user interface.
* `brain.py`: Core logic, API integration, processing, and chatbot response engine.
* `myenv/`: Python virtual environment directory.
