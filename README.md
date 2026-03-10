# TikSver - The Ultimate Social Media Downloader

TikSver is a web application that allows users to download videos from TikTok, Instagram, and X (formerly Twitter) without watermarks. It is built with Python and the Flask micro-framework, and it provides a simple, user-friendly interface for downloading videos at various quality levels.

## Project Overview

This project is a web application that allows users to download videos from TikTok, Instagram, and X (formerly Twitter). It is built with Python and the Flask micro-framework. The application provides a simple user interface where users can paste a video URL, select a video quality, and download the video.

### Features

- **TikTok Downloader**: Download TikTok videos without watermarks.
- **Instagram Downloader**: Download Instagram videos.
- **X (Twitter) Downloader**: Download videos from X (formerly Twitter).
- **Multiple Quality Options**: Choose from SD, Standard, and HD quality for your downloads (HD for TikTok only at the moment).
- **Simple UI**: A clean and intuitive user interface makes it easy to download videos.
- **Responsive Design**: The application is designed to work on both desktop and mobile devices.

### Project Flow

1.  **User Interface**: The user selects the social media platform and is presented with a simple web page where they can paste a video URL.
2.  **Download Request**: When the user clicks the "Download" button, the frontend sends a POST request to the appropriate endpoint on the backend (e.g., `/tiktok/download`).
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
|   |-- style.css
|   `-- videos
|-- templates
|   |-- base.html
|   |-- index.html
|   |-- instagram.html
|   |-- tiktok.html
|   `-- twitter.html
`-- blueprints
    |-- __init__.py
    |-- instagram
    |   |-- __init__.py
    |   `-- routes.py
    |-- tiktok
    |   |-- __init__.py
    |   `-- routes.py
    `-- twitter
        |-- __init__.py
        `-- routes.py
```

### File Descriptions

-   `main.py`: The core of the application, this file initializes the Flask application and registers the Blueprints.
-   `blueprints/`: This directory contains the Blueprints for the application. Each Blueprint corresponds to a different social media platform (TikTok, Instagram, or X).
    -   `routes.py`: Each Blueprint has a `routes.py` file that contains the routes for that platform.
-   `templates/`: This directory contains the HTML templates for the application.
    -   `base.html`: The base template that all other templates extend.
    -   `index.html`: The main landing page of the application.
    -   `tiktok.html`, `instagram.html`, `twitter.html`: The templates for the TikTok, Instagram, and X downloaders, respectively.
-   `static/`: This directory contains static assets, such as CSS, JavaScript, and images.
-   `requirements.txt`: This file lists all the Python dependencies required for the project.
-   `Dockerfile`: This file contains the instructions for building a Docker image of the application. This is used for deploying the application to Firebase Hosting.
-   `devserver.sh`: A shell script for running the Flask development server.
-   `firebase.json`: The configuration file for Firebase Hosting.
-   `README.md`: This file, which contains the project documentation.
-   `GEMINI.md`: This file contains the rules for the Gemini AI.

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
    -   [Install Docker](https://docs.docker.com/get-docker/)
    -   [Install the Firebase CLI](https://firebase.google.com/docs/cli#install_the_firebase_cli)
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
