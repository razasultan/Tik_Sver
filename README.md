# Flask Web App Starter

A Flask starter template as per [these docs](https://flask.palletsprojects.com/en/3.0.x/quickstart/#a-minimal-application).

## Getting Started

Previews should run automatically when starting a workspace.

## Project Overview

This project is a web application that allows users to download TikTok videos without a watermark. It is built with Python and the Flask micro-framework. The application provides a simple user interface where users can paste a TikTok URL, select a video quality, and download the video.

### Project Flow

1.  **User Interface**: The user is presented with a simple web page where they can paste a TikTok URL and select the desired video quality (SD, Standard, or HD).
2.  **Download Request**: When the user clicks the "Download" button, the frontend sends a POST request to the `/download` endpoint on the backend.
3.  **Video Processing**: The backend receives the request and uses the `yt-dlp` library to download the video from the provided URL. The video is saved to the `static/videos` directory.
4.  **Response**: The backend returns a JSON response to the frontend with the stream and download URLs for the processed video.
5.  **Video Display**: The frontend displays the video in a video player and provides a "Download Now" button.
6.  **File Deletion**: A background thread on the server deletes the video file after a set amount of time to conserve storage space.

## File Structure

```
.
|-- Dockerfile
|-- GEMINI.md
|-- README.md
|-- devserver.sh
|-- firebase.json
|-- main.py
|-- requirements.txt
|-- static
|   `-- videos
`-- templates
    `-- index.html
```

### File Descriptions

*   `main.py`: The core of the application, this file contains the Flask web server, including all the routes for handling video downloads, streaming, and serving files.
*   `templates/index.html`: The main HTML file for the user interface. It includes the download form, quality selector, and video player.
*   `static/`: This directory contains static assets, such as CSS, JavaScript, and images. The `videos` subdirectory is used to store the downloaded videos.
*   `requirements.txt`: This file lists all the Python dependencies required for the project.
*   `Dockerfile`: This file contains the instructions for building a Docker image of the application. This is used for deploying the application to Firebase Hosting.
*   `devserver.sh`: A shell script for running the Flask development server.
*   `firebase.json`: The configuration file for Firebase Hosting.
*   `README.md`: This file, which contains the project documentation.
*   `GEMINI.md`: This file contains the rules for the Gemini AI.

## Running the Project Locally

To run the project locally, you will need to have Python 3.11 and `pip` installed.

1.  **Clone the repository**:
    ```bash
    git clone https://github.com/your-username/your-project.git
    cd your-project
    ```
2.  **Create and activate a virtual environment**:
    ```bash
    python -m venv .venv
    source .venv/bin/activate
    ```
3.  **Install the dependencies**:
    ```bash
    pip install -r requirements.txt
    ```
4.  **Run the application**:
    ```bash
    ./devserver.sh
    ```
The application will be available at `http://127.0.0.1:8080`.

## Deployment to Firebase Hosting with Docker

This project is configured to be deployed to Firebase Hosting using a Docker container.

1.  **Install Docker and the Firebase CLI**:
    *   [Install Docker](https://docs.docker.com/get-docker/)
    *   [Install the Firebase CLI](https://firebase.google.com/docs/cli#install_the_firebase_cli)
2.  **Build the Docker image**:
    ```bash
    docker build -t your-image-name .
    ```
3.  **Tag the image for Google Cloud Registry (GCR)**:
    ```bash
    docker tag your-image-name gcr.io/your-project-id/your-image-name
    ```
4.  **Push the image to GCR**:
    ```bash
    docker push gcr.io/your-project-id/your-image-name
    ```
5.  **Deploy to Firebase Hosting**:
    ```bash
    firebase deploy --only hosting
    ```
