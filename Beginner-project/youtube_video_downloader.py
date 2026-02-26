#!/usr/bin/env python3
"""
YouTube Video Downloader
Download YouTube videos and audio using yt-dlp
Note: Requires yt-dlp to be installed: pip install yt-dlp --break-system-packages
"""

import os
import sys
import subprocess
import json

class YouTubeDownloader:
    def __init__(self):
        self.check_ytdlp()
    
    def check_ytdlp(self):
        """Check if yt-dlp is installed"""
        try:
            result = subprocess.run(['yt-dlp', '--version'], 
                                  capture_output=True, text=True, check=True)
            self.ytdlp_available = True
            self.version = result.stdout.strip()
        except (subprocess.CalledProcessError, FileNotFoundError):
            self.ytdlp_available = False
            self.version = None
    
    def get_video_info(self, url):
        """Get video information"""
        if not self.ytdlp_available:
            return {"error": "yt-dlp not installed"}
        
        try:
            cmd = [
                'yt-dlp',
                '--dump-json',
                '--no-playlist',
                url
            ]
            
            result = subprocess.run(cmd, capture_output=True, text=True, check=True)
            info = json.loads(result.stdout)
            
            return {
                'title': info.get('title', 'Unknown'),
                'uploader': info.get('uploader', 'Unknown'),
                'duration': info.get('duration', 0),
                'views': info.get('view_count', 0),
                'likes': info.get('like_count', 0),
                'upload_date': info.get('upload_date', 'Unknown'),
                'description': info.get('description', '')[:200] + '...'
            }
        
        except Exception as e:
            return {"error": str(e)}
    
    def download_video(self, url, quality='best', output_dir='.'):
        """Download video"""
        if not self.ytdlp_available:
            print("❌ yt-dlp is not installed!")
            return False
        
        try:
            # Quality options
            if quality == 'best':
                format_opt = 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best'
            elif quality == 'high':
                format_opt = 'bestvideo[height<=1080][ext=mp4]+bestaudio[ext=m4a]/best[height<=1080]'
            elif quality == 'medium':
                format_opt = 'bestvideo[height<=720][ext=mp4]+bestaudio[ext=m4a]/best[height<=720]'
            elif quality == 'low':
                format_opt = 'bestvideo[height<=480][ext=mp4]+bestaudio[ext=m4a]/best[height<=480]'
            else:
                format_opt = 'best'
            
            cmd = [
                'yt-dlp',
                '-f', format_opt,
                '--merge-output-format', 'mp4',
                '-o', os.path.join(output_dir, '%(title)s.%(ext)s'),
                url
            ]
            
            print("\n📥 Downloading video...")
            result = subprocess.run(cmd)
            
            return result.returncode == 0
        
        except Exception as e:
            print(f"❌ Error: {e}")
            return False
    
    def download_audio(self, url, output_dir='.'):
        """Download audio only"""
        if not self.ytdlp_available:
            print("❌ yt-dlp is not installed!")
            return False
        
        try:
            cmd = [
                'yt-dlp',
                '-x',  # Extract audio
                '--audio-format', 'mp3',
                '--audio-quality', '0',  # Best quality
                '-o', os.path.join(output_dir, '%(title)s.%(ext)s'),
                url
            ]
            
            print("\n🎵 Downloading audio...")
            result = subprocess.run(cmd)
            
            return result.returncode == 0
        
        except Exception as e:
            print(f"❌ Error: {e}")
            return False
    
    def download_playlist(self, url, quality='best', output_dir='.'):
        """Download playlist"""
        if not self.ytdlp_available:
            print("❌ yt-dlp is not installed!")
            return False
        
        try:
            if quality == 'best':
                format_opt = 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best'
            else:
                format_opt = f'bestvideo[height<={quality}][ext=mp4]+bestaudio[ext=m4a]/best'
            
            cmd = [
                'yt-dlp',
                '-f', format_opt,
                '--merge-output-format', 'mp4',
                '-o', os.path.join(output_dir, '%(playlist_index)s - %(title)s.%(ext)s'),
                '--yes-playlist',
                url
            ]
            
            print("\n📥 Downloading playlist...")
            result = subprocess.run(cmd)
            
            return result.returncode == 0
        
        except Exception as e:
            print(f"❌ Error: {e}")
            return False

def format_duration(seconds):
    """Format duration in seconds to HH:MM:SS"""
    hours = seconds // 3600
    minutes = (seconds % 3600) // 60
    secs = seconds % 60
    
    if hours > 0:
        return f"{hours}:{minutes:02d}:{secs:02d}"
    else:
        return f"{minutes}:{secs:02d}"

def format_number(num):
    """Format large numbers with commas"""
    if num >= 1000000:
        return f"{num/1000000:.1f}M"
    elif num >= 1000:
        return f"{num/1000:.1f}K"
    else:
        return str(num)

def display_video_info(info):
    """Display video information"""
    if "error" in info:
        print(f"\n❌ Error: {info['error']}")
        return
    
    print("\n" + "=" * 70)
    print("                      VIDEO INFORMATION")
    print("=" * 70)
    print(f"Title:       {info['title']}")
    print(f"Uploader:    {info['uploader']}")
    print(f"Duration:    {format_duration(info['duration'])}")
    print(f"Views:       {format_number(info['views'])}")
    print(f"Likes:       {format_number(info['likes'])}")
    print(f"Upload Date: {info['upload_date']}")
    print("\nDescription:")
    print(info['description'])
    print("=" * 70)

def install_ytdlp():
    """Guide user to install yt-dlp"""
    print("\n" + "=" * 70)
    print("                 YT-DLP INSTALLATION GUIDE")
    print("=" * 70)
    print("""
yt-dlp is required to download YouTube videos.

Installation methods:

1. Using pip:
   pip install yt-dlp --break-system-packages
   
   or
   
   pip3 install yt-dlp --break-system-packages

2. Using system package manager:
   
   Ubuntu/Debian:
   sudo apt install yt-dlp
   
   macOS (Homebrew):
   brew install yt-dlp
   
   Windows:
   Download from: https://github.com/yt-dlp/yt-dlp/releases

3. After installation, restart this program.
    """)
    print("=" * 70)

def main():
    print("=" * 70)
    print("              YOUTUBE VIDEO DOWNLOADER")
    print("=" * 70)
    
    downloader = YouTubeDownloader()
    
    if not downloader.ytdlp_available:
        print("\n⚠️  yt-dlp is not installed!")
        print(f"This tool requires yt-dlp to function.\n")
        
        install_choice = input("Show installation instructions? (y/n): ")
        if install_choice.lower() == 'y':
            install_ytdlp()
        
        return
    
    print(f"\n✓ yt-dlp version {downloader.version} detected")
    
    # Set download directory
    download_dir = input("\nDownload directory (press Enter for current): ").strip()
    if not download_dir:
        download_dir = os.getcwd()
    elif not os.path.isdir(download_dir):
        print(f"Creating directory: {download_dir}")
        os.makedirs(download_dir, exist_ok=True)
    
    print(f"Downloads will be saved to: {download_dir}")
    
    while True:
        print("\n" + "=" * 70)
        print("Options:")
        print("1. Download video")
        print("2. Download audio only (MP3)")
        print("3. Download playlist")
        print("4. Get video information")
        print("5. Change download directory")
        print("6. Exit")
        print("=" * 70)
        
        choice = input("\nEnter your choice (1-6): ")
        
        if choice == '1':
            # Download video
            url = input("\nEnter YouTube URL: ").strip()
            
            if not url:
                print("URL cannot be empty!")
                continue
            
            # Get video info first
            print("\n⏳ Fetching video information...")
            info = downloader.get_video_info(url)
            
            if "error" not in info:
                display_video_info(info)
                
                print("\nQuality options:")
                print("1. Best quality (highest resolution)")
                print("2. High quality (1080p)")
                print("3. Medium quality (720p)")
                print("4. Low quality (480p)")
                
                quality_choice = input("\nSelect quality (1-4): ")
                quality_map = {
                    '1': 'best',
                    '2': 'high',
                    '3': 'medium',
                    '4': 'low'
                }
                quality = quality_map.get(quality_choice, 'best')
                
                confirm = input("\nStart download? (y/n): ")
                if confirm.lower() == 'y':
                    success = downloader.download_video(url, quality, download_dir)
                    if success:
                        print("\n✓ Download completed!")
                    else:
                        print("\n✗ Download failed!")
            else:
                display_video_info(info)
        
        elif choice == '2':
            # Download audio
            url = input("\nEnter YouTube URL: ").strip()
            
            if not url:
                print("URL cannot be empty!")
                continue
            
            print("\n⏳ Fetching video information...")
            info = downloader.get_video_info(url)
            
            if "error" not in info:
                display_video_info(info)
                
                confirm = input("\nDownload as MP3? (y/n): ")
                if confirm.lower() == 'y':
                    success = downloader.download_audio(url, download_dir)
                    if success:
                        print("\n✓ Download completed!")
                    else:
                        print("\n✗ Download failed!")
            else:
                display_video_info(info)
        
        elif choice == '3':
            # Download playlist
            url = input("\nEnter YouTube playlist URL: ").strip()
            
            if not url:
                print("URL cannot be empty!")
                continue
            
            print("\nQuality options:")
            print("1. Best quality")
            print("2. 1080p")
            print("3. 720p")
            print("4. 480p")
            
            quality_choice = input("\nSelect quality (1-4): ")
            quality_map = {'1': 'best', '2': '1080', '3': '720', '4': '480'}
            quality = quality_map.get(quality_choice, 'best')
            
            confirm = input("\nStart downloading playlist? (y/n): ")
            if confirm.lower() == 'y':
                success = downloader.download_playlist(url, quality, download_dir)
                if success:
                    print("\n✓ Playlist download completed!")
                else:
                    print("\n✗ Playlist download failed!")
        
        elif choice == '4':
            # Get video info
            url = input("\nEnter YouTube URL: ").strip()
            
            if url:
                print("\n⏳ Fetching video information...")
                info = downloader.get_video_info(url)
                display_video_info(info)
        
        elif choice == '5':
            # Change directory
            new_dir = input("\nEnter new download directory: ").strip()
            if os.path.isdir(new_dir):
                download_dir = new_dir
                print(f"✓ Changed to: {download_dir}")
            else:
                create = input("Directory doesn't exist. Create it? (y/n): ")
                if create.lower() == 'y':
                    os.makedirs(new_dir, exist_ok=True)
                    download_dir = new_dir
                    print(f"✓ Created and changed to: {download_dir}")
        
        elif choice == '6':
            print("\n📺 Happy watching!")
            break
        
        else:
            print("Invalid choice. Please select 1-6.")

if __name__ == "__main__":
    main()
