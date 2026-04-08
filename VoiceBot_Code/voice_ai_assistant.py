import streamlit as st
import requests
import numpy as np
import tempfile
import wave
import time
import os
import sounddevice as sd
import scipy.io.wavfile as wavfile
from datetime import datetime
import threading

# ==================== PAGE CONFIGURATION ====================
st.set_page_config(
    page_title="Voice AI Assistant", 
    page_icon="🎙️", 
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==================== CUSTOM CSS ====================
st.markdown("""
<style>
    /* Import Google Font */
    @import url('https://fonts.googleapis.com/css2?family=Inter:opsz,wght@14..32,300;14..32,400;14..32,500;14..32,600;14..32,700&display=swap');
    
    /* Global Styles */
    .stApp {
        background: linear-gradient(135deg, #021A54 0%, #021A54 100%);
        font-family: 'Inter', sans-serif;
    }
    
    /* Hide default Streamlit elements */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* Header Section */
    .hero-section {
        text-align: center;
        padding: 2rem;
        background: linear-gradient(135deg, rgba(255,133,187,0.1) 0%, rgba(255,206,227,0.05) 100%);
        border-radius: 24px;
        margin-bottom: 2rem;
        border: 1px solid rgba(255,206,227,0.2);
    }
    
    .hero-title {
        font-size: 3.5rem;
        font-weight: 800;
        background: linear-gradient(135deg, #FFFFFF 0%, #FF85BB 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.5rem;
    }
    
    .hero-subtitle {
        color: #FFCEE3;
        font-size: 1.2rem;
        opacity: 0.9;
    }
    
    /* Card Styles */
    .glass-card {
        background: rgba(245, 245, 245, 0.08);
        backdrop-filter: blur(10px);
        border-radius: 24px;
        padding: 2rem;
        margin-bottom: 1.5rem;
        border: 1px solid rgba(255, 206, 227, 0.2);
        transition: all 0.3s ease;
    }
    
    .glass-card:hover {
        background: rgba(245, 245, 245, 0.12);
        border-color: rgba(255, 133, 187, 0.4);
    }
    
    .card-title {
        color: #FF85BB;
        font-size: 1.3rem;
        font-weight: 600;
        margin-bottom: 1.5rem;
        display: flex;
        align-items: center;
        gap: 0.5rem;
    }
    
    /* Recording Button */
    .record-button {
        text-align: center;
        margin: 2rem 0;
    }
    
    .record-btn {
        background: linear-gradient(135deg, #FF85BB 0%, #FFCEE3 100%);
        color: #021A54;
        border: none;
        padding: 1rem 2rem;
        font-size: 1.2rem;
        font-weight: 600;
        border-radius: 60px;
        cursor: pointer;
        transition: all 0.3s ease;
        width: auto;
        min-width: 200px;
    }
    
    .record-btn:hover {
        transform: translateY(-2px);
        box-shadow: 0 10px 25px rgba(255, 133, 187, 0.3);
    }
    
    .recording-active {
        animation: pulse 1.5s infinite;
        background: linear-gradient(135deg, #ef4444 0%, #ff6b6b 100%);
    }
    
    @keyframes pulse {
        0% { transform: scale(1); opacity: 1; }
        50% { transform: scale(1.05); opacity: 0.9; }
        100% { transform: scale(1); opacity: 1; }
    }
    
    /* Recording Status */
    .recording-status {
        text-align: center;
        padding: 1.5rem;
        border-radius: 20px;
        background: rgba(255, 133, 187, 0.1);
        margin: 1rem 0;
    }
    
    .status-text {
        color: #FF85BB;
        font-size: 1.1rem;
        font-weight: 500;
        display: flex;
        align-items: center;
        justify-content: center;
        gap: 0.75rem;
    }
    
    .pulse-dot {
        width: 12px;
        height: 12px;
        background-color: #ef4444;
        border-radius: 50%;
        display: inline-block;
        animation: pulse-dot 1s infinite;
    }
    
    @keyframes pulse-dot {
        0% { transform: scale(0.8); opacity: 0.5; }
        100% { transform: scale(1.2); opacity: 1; }
    }
    
    /* Timer Display */
    .timer-display {
        font-size: 2rem;
        font-weight: 700;
        color: #FFCEE3;
        text-align: center;
        margin: 1rem 0;
        font-family: monospace;
    }
    
    /* Upload Area */
    .upload-area {
        background: rgba(255, 255, 255, 0.05);
        border: 2px dashed rgba(255, 206, 227, 0.3);
        border-radius: 20px;
        padding: 2rem;
        text-align: center;
        transition: all 0.3s ease;
    }
    
    .upload-area:hover {
        border-color: #FF85BB;
        background: rgba(255, 133, 187, 0.05);
    }
    
    /* Button Customization */
    .stButton > button {
        background: linear-gradient(135deg, #FF85BB 0%, #FFCEE3 100%);
        color: #021A54;
        font-weight: 600;
        border: none;
        padding: 0.75rem 1.5rem;
        border-radius: 40px;
        transition: all 0.3s ease;
        width: 100%;
        font-size: 1rem;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 20px rgba(255, 133, 187, 0.3);
    }
    
    /* Result Cards */
    .result-card {
        background: rgba(245, 245, 245, 0.08);
        border-radius: 20px;
        padding: 1.25rem;
        margin: 1rem 0;
        border-left: 4px solid #FF85BB;
    }
    
    .result-label {
        color: #FFCEE3;
        font-size: 0.75rem;
        text-transform: uppercase;
        letter-spacing: 1px;
        margin-bottom: 0.5rem;
    }
    
    .result-value {
        color: #F5F5F5;
        font-size: 1rem;
        line-height: 1.5;
    }
    
    .intent-badge {
        display: inline-block;
        background: linear-gradient(135deg, #FF85BB 0%, #FFCEE3 100%);
        color: #021A54;
        padding: 0.25rem 1rem;
        border-radius: 20px;
        font-size: 0.85rem;
        font-weight: 600;
    }
    
    /* Confidence Bar */
    .confidence-bar-bg {
        background: rgba(245, 245, 245, 0.2);
        border-radius: 10px;
        height: 8px;
        overflow: hidden;
        margin: 0.5rem 0;
    }
    
    .confidence-bar-fill {
        background: linear-gradient(90deg, #FF85BB, #FFCEE3);
        height: 100%;
        border-radius: 10px;
        transition: width 0.5s ease;
    }
    
    /* Tabs Styling */
    .stTabs [data-baseweb="tab-list"] {
        gap: 1rem;
        background: rgba(245, 245, 245, 0.05);
        border-radius: 12px;
        padding: 0.5rem;
    }
    
    .stTabs [data-baseweb="tab"] {
        border-radius: 8px;
        padding: 0.5rem 1.5rem;
        color: #FFCEE3;
        font-weight: 500;
    }
    
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #FF85BB 0%, #FFCEE3 100%);
        color: #021A54;
    }
    
    /* Divider */
    .divider {
        height: 1px;
        background: linear-gradient(90deg, transparent, rgba(255, 206, 227, 0.3), transparent);
        margin: 1.5rem 0;
    }
    
    /* Success/Error Messages */
    .success-message {
        background: rgba(255, 133, 187, 0.15);
        border: 1px solid rgba(255, 133, 187, 0.3);
        border-radius: 12px;
        padding: 0.75rem;
        text-align: center;
        color: #FFCEE3;
        margin-top: 1rem;
    }
    
    .error-message {
        background: rgba(239, 68, 68, 0.15);
        border: 1px solid rgba(239, 68, 68, 0.3);
        border-radius: 12px;
        padding: 0.75rem;
        text-align: center;
        color: #ef4444;
        margin-top: 1rem;
    }
    
    /* Wave Animation */
    .wave-container {
        display: flex;
        justify-content: center;
        align-items: center;
        gap: 4px;
        height: 60px;
        margin: 1rem 0;
    }
    
    .wave-bar {
        width: 4px;
        height: 30px;
        background: linear-gradient(135deg, #FF85BB, #FFCEE3);
        border-radius: 2px;
        animation: wave 0.5s ease-in-out infinite alternate;
    }
    
    @keyframes wave {
        0% { height: 20px; }
        100% { height: 60px; }
    }
    
    /* Responsive */
    @media (max-width: 768px) {
        .hero-title {
            font-size: 2rem;
        }
        .glass-card {
            padding: 1rem;
        }
    }
</style>
""", unsafe_allow_html=True)

# ==================== SESSION STATE ====================
if 'recording' not in st.session_state:
    st.session_state.recording = False
if 'audio_data' not in st.session_state:
    st.session_state.audio_data = None
if 'sample_rate' not in st.session_state:
    st.session_state.sample_rate = 16000

# ==================== AUDIO RECORDING FUNCTIONS ====================
def record_audio(duration=None):
    """Record audio from microphone"""
    sample_rate = 16000
    st.session_state.sample_rate = sample_rate
    
    if duration:
        # Record for fixed duration
        st.session_state.recording = True
        audio_data = sd.rec(int(duration * sample_rate), samplerate=sample_rate, channels=1, dtype='int16')
        sd.wait()
        st.session_state.audio_data = audio_data.flatten()
        st.session_state.recording = False
    else:
        # Continuous recording until stopped (handled by button)
        pass

def save_audio_to_wav(audio_data, sample_rate, filename):
    """Save audio data to WAV file"""
    wavfile.write(filename, sample_rate, audio_data.astype(np.int16))

# ==================== SIDEBAR ====================
with st.sidebar:
    st.markdown("### 🎙️ Voice AI Assistant")
    st.markdown("---")
    
    # System Status
    st.markdown("### 📊 System Status")
    col1, col2 = st.columns(2)
    with col1:
        st.metric("Status", "Online", "Active")
    with col2:
        st.metric("Version", "3.0", "Latest")
    
    st.markdown("---")
    
    # Audio Settings
    st.markdown("### 🎵 Audio Settings")
    recording_duration = st.slider("Recording Duration (seconds)", 3, 30, 10, help="Maximum recording length")
    
    st.markdown("---")
    
    # Stats
    st.markdown("### 📈 Today's Stats")
    st.metric("Total Requests", "156", "+23")
    st.metric("Success Rate", "98.5%", "+1.2%")
    
    st.markdown("---")
    
    # Device Info
    st.markdown("### 🎤 Audio Devices")
    try:
        devices = sd.query_devices()
        input_devices = [d for d in devices if d['max_input_channels'] > 0]
        st.info(f"Found {len(input_devices)} input device(s)")
    except:
        st.warning("No audio devices found")
    
    st.markdown("---")
    
    # Example Queries
    with st.expander("💡 Example Queries"):
        st.markdown("""
            - "Where is my order?"
            - "Cancel my order"
            - "I need a refund"
            - "Payment failed"
            - "Delivery is late"
            - "Product information"
        """)

# ==================== MAIN CONTENT ====================
# Hero Section
st.markdown("""
    <div class="hero-section">
        <div class="hero-title">🎙️ Voice AI Assistant</div>
        <div class="hero-subtitle">Intelligent Customer Support with Voice Recognition</div>
    </div>
""", unsafe_allow_html=True)

# Create Tabs for Different Input Methods
tab1, tab2 = st.tabs(["🎤 Live Voice Recording", "📁 File Upload"])

# ==================== TAB 1: LIVE VOICE RECORDING ====================
with tab1:
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.markdown('<div class="card-title">🎤 Live Voice Recording</div>', unsafe_allow_html=True)
    
    # Recording Controls
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        if not st.session_state.recording:
            if st.button("🎙️ Start Recording", use_container_width=True, key="start_btn"):
                st.session_state.recording = True
                st.session_state.audio_data = None
                st.rerun()
        else:
            if st.button("⏹️ Stop Recording", use_container_width=True, key="stop_btn"):
                st.session_state.recording = False
                st.rerun()
    
    # Recording Status and Visualization
    if st.session_state.recording:
        # Record audio in background
        sample_rate = 16000
        duration = recording_duration
        
        with st.spinner("Recording in progress..."):
            # Record audio
            audio_data = sd.rec(int(duration * sample_rate), samplerate=sample_rate, channels=1, dtype='int16')
            
            # Show animated wave while recording
            st.markdown("""
                <div class="recording-status">
                    <div class="status-text">
                        <span class="pulse-dot"></span>
                        🔴 Recording in progress...
                    </div>
                </div>
                <div class="wave-container">
                    <div class="wave-bar" style="animation-delay: 0s"></div>
                    <div class="wave-bar" style="animation-delay: 0.1s"></div>
                    <div class="wave-bar" style="animation-delay: 0.2s"></div>
                    <div class="wave-bar" style="animation-delay: 0.3s"></div>
                    <div class="wave-bar" style="animation-delay: 0.4s"></div>
                    <div class="wave-bar" style="animation-delay: 0.5s"></div>
                    <div class="wave-bar" style="animation-delay: 0.6s"></div>
                    <div class="wave-bar" style="animation-delay: 0.7s"></div>
                    <div class="wave-bar" style="animation-delay: 0.8s"></div>
                </div>
            """, unsafe_allow_html=True)
            
            # Wait for recording to complete
            sd.wait()
            
            # Store audio data
            st.session_state.audio_data = audio_data.flatten()
            
            # Auto-process after recording
            time.sleep(0.5)
            
            if st.session_state.audio_data is not None and len(st.session_state.audio_data) > 0:
                with st.spinner("🎧 Processing your voice..."):
                    # Save to temporary file
                    temp_file = tempfile.NamedTemporaryFile(delete=False, suffix=".wav")
                    wavfile.write(temp_file.name, sample_rate, st.session_state.audio_data.astype(np.int16))
                    
                    # Send to backend
                    try:
                        with open(temp_file.name, "rb") as f:
                            response = requests.post(
                                "http://127.0.0.1:8000/voicebot",
                                files={"file": f},
                                timeout=30
                            )
                        
                        if response.status_code == 200:
                            data = response.json()
                            
                            # Display Results
                            st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
                            st.markdown('<div class="card-title">📊 Analysis Results</div>', unsafe_allow_html=True)
                            
                            # Transcription
                            st.markdown(f"""
                                <div class="result-card">
                                    <div class="result-label">📝 TRANSCRIPTION</div>
                                    <div class="result-value">"{data['transcription']}"</div>
                                </div>
                            """, unsafe_allow_html=True)
                            
                            # Intent and Confidence
                            col1, col2 = st.columns(2)
                            
                            with col1:
                                st.markdown(f"""
                                    <div class="result-card">
                                        <div class="result-label">🎯 DETECTED INTENT</div>
                                        <div><span class="intent-badge">{data['intent']}</span></div>
                                    </div>
                                """, unsafe_allow_html=True)
                            
                            with col2:
                                confidence_pct = data['confidence'] * 100
                                st.markdown(f"""
                                    <div class="result-card">
                                        <div class="result-label">📊 CONFIDENCE SCORE</div>
                                        <div class="result-value">{confidence_pct:.1f}%</div>
                                        <div class="confidence-bar-bg">
                                            <div class="confidence-bar-fill" style="width: {confidence_pct:.1f}%"></div>
                                        </div>
                                    </div>
                                """, unsafe_allow_html=True)
                            
                            # AI Response
                            st.markdown(f"""
                                <div class="result-card">
                                    <div class="result-label">💬 AI RESPONSE</div>
                                    <div class="result-value">{data['response']}</div>
                                </div>
                            """, unsafe_allow_html=True)
                            
                            # Audio Output
                            st.markdown("""
                                <div class="result-card">
                                    <div class="result-label">🔊 VOICE RESPONSE</div>
                                </div>
                            """, unsafe_allow_html=True)
                            st.audio(data["audio_file"], format="audio/wav")
                            
                            st.markdown('<div class="success-message">✅ Audio processed successfully!</div>', unsafe_allow_html=True)
                            st.balloons()
                        else:
                            st.markdown(f'<div class="error-message">❌ Error {response.status_code}: Failed to process audio</div>', unsafe_allow_html=True)
                    
                    except requests.exceptions.ConnectionError:
                        st.markdown('<div class="error-message">🔌 Cannot connect to backend server! Make sure it\'s running on http://127.0.0.1:8000</div>', unsafe_allow_html=True)
                    except Exception as e:
                        st.markdown(f'<div class="error-message">❌ Error: {str(e)}</div>', unsafe_allow_html=True)
                    
                    # Clean up
                    os.unlink(temp_file.name)
            else:
                st.warning("No audio recorded. Please try again.")
            
            # Reset recording state
            st.session_state.recording = False
            st.rerun()
    
    else:
        st.markdown("""
            <div class="upload-area">
                🎙️ Click "Start Recording" to begin speaking
                <br><small>Your voice will be recorded and processed automatically</small>
            </div>
        """, unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)

# ==================== TAB 2: FILE UPLOAD ====================
with tab2:
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.markdown('<div class="card-title">📁 File Upload</div>', unsafe_allow_html=True)
    
    uploaded_file = st.file_uploader(
        "Choose a WAV file", 
        type=["wav"],
        help="Upload a pre-recorded WAV file for processing"
    )
    
    if uploaded_file is not None:
        st.markdown('<div class="upload-area">', unsafe_allow_html=True)
        st.markdown("#### 🎵 Audio Preview")
        st.audio(uploaded_file, format="audio/wav")
        
        # File info
        file_size_kb = uploaded_file.size / 1024
        st.caption(f"📄 {uploaded_file.name} • {file_size_kb:.1f} KB")
        st.markdown('</div>', unsafe_allow_html=True)
        
        # Process button
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            process_file = st.button("🚀 Process Audio", use_container_width=True, key="file_process")
        
        if process_file:
            with st.spinner("🔄 Processing your audio..."):
                # Progress simulation
                progress_bar = st.progress(0)
                for i in range(100):
                    time.sleep(0.01)
                    progress_bar.progress(i + 1)
                
                # Send to backend
                try:
                    files = {"file": uploaded_file}
                    response = requests.post(
                        "http://127.0.0.1:8000/voicebot",
                        files=files,
                        timeout=30
                    )
                    
                    if response.status_code == 200:
                        data = response.json()
                        
                        # Display Results
                        st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
                        st.markdown('<div class="card-title">📊 Analysis Results</div>', unsafe_allow_html=True)
                        
                        # Transcription
                        st.markdown(f"""
                            <div class="result-card">
                                <div class="result-label">📝 TRANSCRIPTION</div>
                                <div class="result-value">"{data['transcription']}"</div>
                            </div>
                        """, unsafe_allow_html=True)
                        
                        # Intent and Confidence
                        col1, col2 = st.columns(2)
                        
                        with col1:
                            st.markdown(f"""
                                <div class="result-card">
                                    <div class="result-label">🎯 DETECTED INTENT</div>
                                    <div><span class="intent-badge">{data['intent']}</span></div>
                                </div>
                            """, unsafe_allow_html=True)
                        
                        with col2:
                            confidence_pct = data['confidence'] * 100
                            st.markdown(f"""
                                <div class="result-card">
                                    <div class="result-label">📊 CONFIDENCE SCORE</div>
                                    <div class="result-value">{confidence_pct:.1f}%</div>
                                    <div class="confidence-bar-bg">
                                        <div class="confidence-bar-fill" style="width: {confidence_pct:.1f}%"></div>
                                    </div>
                                </div>
                            """, unsafe_allow_html=True)
                        
                        # AI Response
                        st.markdown(f"""
                            <div class="result-card">
                                <div class="result-label">💬 AI RESPONSE</div>
                                <div class="result-value">{data['response']}</div>
                            </div>
                        """, unsafe_allow_html=True)
                        
                        # Audio Output
                        st.markdown("""
                            <div class="result-card">
                                <div class="result-label">🔊 VOICE RESPONSE</div>
                            </div>
                        """, unsafe_allow_html=True)
                        st.audio(data["audio_file"], format="audio/wav")
                        
                        st.markdown('<div class="success-message">✅ Audio processed successfully!</div>', unsafe_allow_html=True)
                        st.balloons()
                    else:
                        st.markdown(f'<div class="error-message">❌ Error {response.status_code}: Failed to process audio</div>', unsafe_allow_html=True)
                        
                except requests.exceptions.ConnectionError:
                    st.markdown('<div class="error-message">🔌 Cannot connect to backend server! Make sure it\'s running on http://127.0.0.1:8000</div>', unsafe_allow_html=True)
                except Exception as e:
                    st.markdown(f'<div class="error-message">❌ Error: {str(e)}</div>', unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)

# ==================== FOOTER ====================
st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
st.markdown("""
    <div style="text-align: center; color: rgba(245,245,245,0.5); font-size: 0.8rem; padding: 1rem;">
        🎙️ Voice AI Assistant | Powered by AI | Direct Microphone Recording | © 2024
    </div>
""", unsafe_allow_html=True)