# YouTube Video Downloader

A Django web application that allows users to download YouTube videos easily. This application provides a clean, user-friendly interface for downloading videos from YouTube.

## Features

- Simple and intuitive user interface
- Downloads YouTube videos in the best available quality
- Handles special characters in video titles
- Provides clear error messages
- Responsive design that works on all devices

## Technologies Used

- Django 5.2
- yt-dlp (for YouTube video downloading)
- HTML/CSS for the frontend

## Installation

1. Clone the repository:
```
git clone https://github.com/yourusername/youtube-downloader.git
cd youtube-downloader
```

2. Create a virtual environment:
```
python -m venv venv
```

3. Activate the virtual environment:
- Windows:
```
venv\Scripts\activate
```
- macOS/Linux:
```
source venv/bin/activate
```

4. Install the required packages:
```
pip install -r requirements.txt
```

5. Run migrations:
```
python manage.py migrate
```

6. Start the development server:
```
python manage.py runserver
```

7. Open your browser and navigate to `http://127.0.0.1:8000/`

## Usage

1. Open the application in your web browser
2. Paste a YouTube video URL into the input field
3. Click the "Download Video" button
4. The video will be downloaded and saved to your computer

## Project Structure

```
youtube-downloader/
├── downloads/              # Directory for downloaded videos
├── downloader/             # Main application
│   ├── templates/          # HTML templates
│   ├── views.py            # View functions
│   └── urls.py             # URL patterns
├── youtube_downloader/     # Project settings
├── manage.py               # Django management script
├── requirements.txt        # Project dependencies
└── README.md               # Project documentation
```

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgments

- [yt-dlp](https://github.com/yt-dlp/yt-dlp) for the YouTube downloading functionality
- [Django](https://www.djangoproject.com/) for the web framework 