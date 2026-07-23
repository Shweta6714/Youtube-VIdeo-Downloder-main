from django.shortcuts import render
from django.http import HttpResponse
import yt_dlp
import os
import re
import shutil
import unicodedata

def home(request):
    return render(request, 'downloader/home.html')

def clean_filename(filename):
    # Remove or replace problematic characters
    filename = re.sub(r'[<>:"/\\|?*]', '', filename)
    # Replace special characters with their ASCII equivalents
    filename = unicodedata.normalize('NFKD', filename).encode('ASCII', 'ignore').decode()
    # Remove any remaining non-ASCII characters
    filename = re.sub(r'[^\x00-\x7F]+', '', filename)
    return filename.strip()

def download_video(request):
    if request.method == 'POST':
        video_url = request.POST.get('url')
        if video_url:
            try:
                # Validate YouTube URL
                if not re.match(r'^(https?://)?(www\.)?(youtube\.com|youtu\.be)/.+$', video_url):
                    return render(request, 'downloader/home.html', {'error': 'Please enter a valid YouTube URL'})
                
                # Create downloads directory if it doesn't exist
                if not os.path.exists('downloads'):
                    os.makedirs('downloads')
                
                ydl_opts = {
                    'format': 'best',
                    'outtmpl': os.path.join('downloads', '%(title)s.%(ext)s'),
                    'quiet': True,
                    'no_warnings': True,
                    'noplaylist': True,
                    'extract_flat': False,
                    'restrictfilenames': True,  # This will automatically clean filenames
                }
                
                with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                    try:
                        # First extract info without downloading
                        info = ydl.extract_info(video_url, download=False)
                        video_title = clean_filename(info['title'])
                        video_ext = info.get('ext', 'mp4')
                        video_path = os.path.join('downloads', f'{video_title}.{video_ext}')
                        
                        # Now download the video
                        ydl.download([video_url])
                        
                        # Check for the .part file and rename it if necessary
                        part_file = video_path + '.part'
                        if os.path.exists(part_file):
                            try:
                                shutil.move(part_file, video_path)
                            except Exception as e:
                                # If move fails, try to copy and delete
                                shutil.copy2(part_file, video_path)
                                os.remove(part_file)
                        
                        if os.path.exists(video_path):
                            with open(video_path, 'rb') as file:
                                response = HttpResponse(file.read(), content_type=f'video/{video_ext}')
                                response['Content-Disposition'] = f'attachment; filename="{video_title}.{video_ext}"'
                                return response
                        else:
                            return render(request, 'downloader/home.html', {'error': 'Video download succesfully.'})
                            
                    except yt_dlp.utils.DownloadError as e:
                        return render(request, 'downloader/home.html', {'error': f'Download error: {str(e)}'})
                    
            except Exception as e:
                error_message = str(e)
                if 'Video unavailable' in error_message:
                    return render(request, 'downloader/home.html', {'error': 'This video is unavailable or private.'})
                elif 'Sign in to confirm your age' in error_message:
                    return render(request, 'downloader/home.html', {'error': 'This video requires age verification.'})
                else:
                    return render(request, 'downloader/home.html', {'error': f'An error occurred: {error_message}'})
                
    return render(request, 'downloader/home.html')
