# Automation Software

This project is a web-based application that provides three core automation functions:

1.  **Mass UGC Creation:** Automatically generates user-generated content.
2.  **Long-Form Advertisement Generation:** Creates 15-second advertising videos.
3.  **Ad Copy to Photo Conversion:** Converts written ad copy into a photo asset.

## Tech Stack

*   **Backend:** Python (Flask)
*   **Frontend:** HTML, CSS, JavaScript
*   **AI Components (Placeholders):**
    *   Seedream
    *   NanoBanana
    *   VO3

## Project Structure

*   `app/backend/`: Contains the Flask server, API endpoints, and placeholder AI modules.
*   `app/frontend/`: Contains the `index.html` file for the user interface.

## How to Run

1.  **Install Dependencies:**
    ```bash
    pip install -r app/backend/requirements.txt
    ```

2.  **Start the Backend Server:**
    ```bash
    python app/backend/server.py
    ```

3.  **Open the Frontend:**
    Open the `app/frontend/index.html` file in your web browser.

## Usage

Each function has its own section in the user interface. You can provide optional input (prompts or photos) or use the "Generate (Default)" button to run the automation without any specific input. The results will be displayed in the output area for each section.