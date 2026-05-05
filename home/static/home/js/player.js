// player.js
class MusicPlayer {
    constructor() {
        this.audio = document.getElementById('audioPlayer');
        this.playBtn = document.getElementById('mainPlayBtn');
        this.progressBar = document.getElementById('progressBar');
        this.currentTimeEl = document.getElementById('currentTime');
        this.totalTimeEl = document.getElementById('totalTime');
        this.volumeBar = document.getElementById('volumeBar');
        this.playerCover = document.getElementById('playerCoverImg');
        this.playerTitle = document.getElementById('playerTitle');
        this.playerArtist = document.getElementById('playerArtist');
        this.volIcon = document.querySelector('.vol-icon');
        
        this.currentSongIndex = -1;
        this.allSongCards = [];
        this.isPlaying = false;
        this.isMuted = false;
        this.lastVolume = 80;
        
        this.initializeEventListeners();
        this.collectSongs();
    }
    
    collectSongs() {
        this.allSongCards = Array.from(document.querySelectorAll('.song-card[data-audio]'));
    }
    
    initializeEventListeners() {
        this.audio.addEventListener('timeupdate', () => this.updateProgress());
        this.audio.addEventListener('loadedmetadata', () => this.updateDuration());
        this.audio.addEventListener('ended', () => this.nextSong());
        this.audio.addEventListener('play', () => this.onPlay());
        this.audio.addEventListener('pause', () => this.onPause());
        
        document.addEventListener('click', (e) => this.handleDocumentClick(e));
    }
    
    playSong(btn) {
        const card = btn.closest('.song-card');
        const audioSrc = card.getAttribute('data-audio');
        const title = card.getAttribute('data-title');
        const artist = card.getAttribute('data-artist');
        const cover = card.getAttribute('data-cover');
        const index = parseInt(card.getAttribute('data-index'));
        
        if (!audioSrc) return;
        
        this.clearPlayingState();
        
        card.classList.add('playing-now');
        btn.classList.add('playing');
        btn.querySelector('.play-icon').textContent = '⏸';
        
        if (this.currentSongIndex === index && this.audio.src.includes(audioSrc)) {
            this.togglePlay();
        } else {
            this.currentSongIndex = index;
            this.audio.src = audioSrc;
            this.playerCover.src = cover || '';
            this.playerTitle.textContent = title;
            this.playerArtist.textContent = artist;
            this.audio.load();
            this.audio.play().then(() => {
                this.isPlaying = true;
                this.updatePlayButton();
            }).catch(e => console.log('Play error:', e));
        }
    }
    
    togglePlay() {
        if (!this.audio.src) {
            if (this.allSongCards.length > 0) {
                const firstBtn = this.allSongCards[0].querySelector('.card-play-btn');
                if (firstBtn) this.playSong(firstBtn);
            }
            return;
        }
        
        if (this.isPlaying) {
            this.audio.pause();
        } else {
            this.audio.play();
        }
    }
    
    prevSong() {
        if (this.allSongCards.length === 0) return;
        let newIndex = this.currentSongIndex - 1;
        if (newIndex < 0) newIndex = this.allSongCards.length - 1;
        const btn = this.allSongCards[newIndex].querySelector('.card-play-btn');
        if (btn) this.playSong(btn);
    }
    
    nextSong() {
        if (this.allSongCards.length === 0) return;
        let newIndex = this.currentSongIndex + 1;
        if (newIndex >= this.allSongCards.length) newIndex = 0;
        const btn = this.allSongCards[newIndex].querySelector('.card-play-btn');
        if (btn) this.playSong(btn);
    }
    
    updateProgress() {
        if (this.audio.duration) {
            const percent = (this.audio.currentTime / this.audio.duration) * 100;
            this.progressBar.value = percent;
            this.currentTimeEl.textContent = this.formatTime(this.audio.currentTime);
        }
    }
    
    updateDuration() {
        this.totalTimeEl.textContent = this.formatTime(this.audio.duration);
        this.progressBar.value = 0;
        this.currentTimeEl.textContent = '0:00';
    }
    
    seekTo(value) {
        if (this.audio.duration) {
            this.audio.currentTime = (value / 100) * this.audio.duration;
        }
    }
    
    setVolume(value) {
        this.audio.volume = value / 100;
        this.volumeBar.value = value;
        this.updateVolumeIcon(value);
        if (value > 0) {
            this.isMuted = false;
            this.lastVolume = value;
        }
    }
    
    toggleMute() {
        if (this.isMuted) {
            this.audio.volume = this.lastVolume / 100;
            this.volumeBar.value = this.lastVolume;
        } else {
            this.lastVolume = this.volumeBar.value;
            this.audio.volume = 0;
            this.volumeBar.value = 0;
        }
        this.isMuted = !this.isMuted;
        this.updateVolumeIcon(this.volumeBar.value);
    }
    
    updateVolumeIcon(value) {
        if (value == 0) {
            this.volIcon.textContent = '🔇';
        } else if (value < 50) {
            this.volIcon.textContent = '🔉';
        } else {
            this.volIcon.textContent = '🔊';
        }
    }
    
    updatePlayButton() {
        this.playBtn.textContent = this.isPlaying ? '⏸' : '▶';
    }
    
    clearPlayingState() {
        document.querySelectorAll('.song-card').forEach(c => c.classList.remove('playing-now'));
        document.querySelectorAll('.card-play-btn').forEach(b => {
            b.classList.remove('playing');
            b.querySelector('.play-icon').textContent = '▶';
        });
    }
    
    onPlay() {
        this.isPlaying = true;
        this.updatePlayButton();
    }
    
    onPause() {
        this.isPlaying = false;
        this.updatePlayButton();
    }
    
    handleDocumentClick(e) {
        const card = e.target.closest('.song-card');
        if (card && !e.target.closest('a') && !e.target.closest('button')) {
            const btn = card.querySelector('.card-play-btn');
            if (btn) this.playSong(btn);
        }
    }
    
    formatTime(seconds) {
        if (isNaN(seconds)) return '0:00';
        const m = Math.floor(seconds / 60);
        const s = Math.floor(seconds % 60);
        return `${m}:${s < 10 ? '0' : ''}${s}`;
    }
}

// Initialize player when DOM is ready
document.addEventListener('DOMContentLoaded', () => {
    window.player = new MusicPlayer();
});