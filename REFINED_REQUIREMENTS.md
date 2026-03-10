# Refined Project Requirements & Implementation Plan

This document outlines the requirements and a proposed implementation plan for extending the Flask video downloader application.

## Table of Contents

1.  **Phase 1: Multi-Platform Downloader**
    *   1.1. High-Level Goal
    *   1.2. Functional Requirements
    *   1.3. Technical Implementation Plan
    *   1.4. UI/UX Changes
2.  **Phase 2: YouTube Shorts Integration**
    *   2.1. High-Level Goal
    *   2.2. Functional Requirements
    *   2.3. Prerequisites
    *   2.4. Technical Implementation Plan
    *   2.5. UI/UX Changes

---

## 1. Phase 1: Multi-Platform Downloader

### 1.1. High-Level Goal

To expand the application from a single-purpose TikTok downloader to a multi-platform tool that also supports downloading videos from **Instagram** and **X (formerly Twitter)**.

### 1.2. Functional Requirements

-   The application shall provide separate, dedicated pages for downloading videos from TikTok, Instagram, and X.
-   Each page will feature a URL input field for the user to paste a link from the respective platform.
-   The core download logic should be robust enough to handle video URLs from all three platforms.
-   The user interface should be intuitive, allowing easy navigation between the different downloaders.

### 1.3. Technical Implementation Plan

-   **Refactor with Flask Blueprints:** To keep the code organized and modular, we will refactor the application to use Flask Blueprints.
    -   Create a `blueprints` directory.
    -   Inside `blueprints`, create separate modules for each platform (e.g., `tiktok`, `instagram`, `twitter`).
    -   Each module will contain a `routes.py` file defining the specific routes for that platform (e.g., `/`, `/download`).
-   **Centralize Download Logic:** The `yt-dlp` library already supports all target platforms. We will create a utility function that takes a video URL, extracts the video and its metadata, and saves it. This function will be called by the route handlers in each blueprint.
-   **Update Application Factory:** The main `create_app` function will be updated to register the new blueprints.

### 1.4. UI/UX Changes

-   **Navigation Bar:** A navigation bar will be added to the main layout template to allow users to switch between the "TikTok Downloader," "Instagram Downloader," and "X Downloader" pages.
-   **Individual Pages:** Each downloader will have its own page, tailored with instructions specific to that platform (e.g., "How to copy an Instagram video link").

---

## 2. Phase 2: YouTube Shorts Integration

### 2.1. High-Level Goal

To allow users to directly upload a downloaded video to their YouTube channel as a "Short," with control over its title, and privacy status.

### 2.2. Functional Requirements

-   After a video is successfully downloaded, the user shall be presented with an option to "Upload to YouTube."
-   The system must extract the video's original caption/title and hashtags from the source platform (e.g., TikTok).
-   The YouTube video title shall be pre-filled with the extracted caption/title. The total length (title + hashtags) must not exceed YouTube's 100-character limit for Shorts titles.
-   The user must be able to select the video's privacy status on YouTube from the following options: `Public`, `Private`, `Unlisted`, or `Draft` (if the API supports it, otherwise default to `Private`).
-   The system must handle authentication with the user's Google account to gain permission to upload videos.

### 2.3. Prerequisites

-   **Google Cloud Project:** The user (or developer) will need to set up a project in the Google Cloud Console.
-   **Enable YouTube Data API v3:** This API must be enabled for the project.
-   **OAuth 2.0 Credentials:** OAuth 2.0 client credentials (`client_id` and `client_secret`) must be generated and the `client_secrets.json` file must be added to the project. This file **must** be added to `.gitignore` and managed via environment variables or a secure secret management system.

### 2.4. Technical Implementation Plan

-   **Add New Dependencies:**
    -   `google-api-python-client`: The official Google client library for Python.
    -   `google-auth-oauthlib`: To handle the OAuth 2.0 flow.
-   **OAuth 2.0 Flow:**
    -   Implement routes to handle the OAuth 2.0 authorization flow: one to redirect the user to Google for consent, and a callback route to handle the response and securely store the access/refresh tokens in the user's session.
-   **YouTube Upload Service:**
    -   Create a new service or utility module responsible for interacting with the YouTube Data API.
    -   This module will contain a function that accepts a video file path, title, description, and privacy status.
    -   The function will use the authenticated API client to upload the video. The video must be identified as a Short, which is typically done by ensuring its aspect ratio is vertical (e.g., 9:16) and its duration is under 60 seconds.
-   **Metadata Extraction:** The `yt-dlp` download utility will be enhanced to extract the video title/description and hashtags, which will be passed to the frontend.

### 2.5. UI/UX Changes

-   **YouTube Upload Form:** On the video download success page, a new section will appear.
-   This section will contain:
    -   A "Login with Google" button if the user is not yet authenticated.
    -   An editable "Title" field, pre-populated with the video's metadata.
    -   A dropdown menu to select the privacy status (`Public`, `Private`, etc.).
    -   An "Upload to YouTube" button.
-   **Status Updates:** The UI will provide feedback to the user during the upload process (e.g., "Uploading...", "Upload successful!").
