"""
Ultra-Luxury Interactive Jewellery Landing Page
Built with Streamlit + Custom HTML/CSS Animations
Featuring liquid-glass aesthetics, golden particles, and cinematic animations
"""

import streamlit as st
import streamlit.components.v1 as components

# Page Configuration
st.set_page_config(
    page_title="Éclat Jewellery - Where Brilliance Meets Eternity",
    page_icon="💎",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom CSS with Luxury Animations
st.markdown("""
<meta http-equiv="Cache-Control" content="no-cache, no-store, must-revalidate">
<meta http-equiv="Pragma" content="no-cache">
<meta http-equiv="Expires" content="0">
<style>
    /* Import Luxury Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400;500;600;700&family=Lato:wght@300;400;700&display=swap');
    
    /* Global Styles */
    * {
        margin: 0;
        padding: 0;
        box-sizing: border-box;
    }
    
    /* Hide Streamlit Branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    .stDeployButton {visibility: hidden;}
    
    /* Remove default Streamlit padding */
    .block-container {
        padding: 0 !important;
        max-width: 100% !important;
    }
    
    /* Body Styling */
    .stApp {
        background: linear-gradient(135deg, #f5f0eb 0%, #fefcfa 50%, #f9f6f2 100%);
        overflow-x: hidden;
    }
    
    /* ========== HERO SECTION ========== */
    .hero-container {
        position: relative;
        width: 100%;
        min-height: 100vh;
        display: flex;
        align-items: center;
        justify-content: center;
        overflow: hidden;
        background: linear-gradient(135deg, #1a1410 0%, #2d2419 50%, #1a1410 100%);
    }
    
    /* Animated Gold Particles Background */
    .particles-layer {
        position: absolute;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        overflow: hidden;
        z-index: 1;
    }
    
    .particle {
        position: absolute;
        width: 4px;
        height: 4px;
        background: radial-gradient(circle, #d4af37 0%, transparent 70%);
        border-radius: 50%;
        opacity: 0;
        animation: sparkleFloat 8s infinite ease-in-out;
        box-shadow: 0 0 10px #d4af37, 0 0 20px #d4af37;
    }
    
    .particle:nth-child(1) { left: 10%; animation-delay: 0s; animation-duration: 7s; }
    .particle:nth-child(2) { left: 20%; animation-delay: 1.5s; animation-duration: 9s; }
    .particle:nth-child(3) { left: 30%; animation-delay: 3s; animation-duration: 6s; }
    .particle:nth-child(4) { left: 40%; animation-delay: 0.5s; animation-duration: 8s; }
    .particle:nth-child(5) { left: 50%; animation-delay: 2s; animation-duration: 7.5s; }
    .particle:nth-child(6) { left: 60%; animation-delay: 1s; animation-duration: 8.5s; }
    .particle:nth-child(7) { left: 70%; animation-delay: 2.5s; animation-duration: 7s; }
    .particle:nth-child(8) { left: 80%; animation-delay: 0.8s; animation-duration: 9s; }
    .particle:nth-child(9) { left: 90%; animation-delay: 1.8s; animation-duration: 6.5s; }
    .particle:nth-child(10) { left: 15%; animation-delay: 3.5s; animation-duration: 8s; }
    .particle:nth-child(11) { left: 25%; animation-delay: 0.3s; animation-duration: 7.8s; }
    .particle:nth-child(12) { left: 35%; animation-delay: 2.2s; animation-duration: 8.2s; }
    .particle:nth-child(13) { left: 45%; animation-delay: 1.3s; animation-duration: 7.3s; }
    .particle:nth-child(14) { left: 55%; animation-delay: 3.2s; animation-duration: 8.8s; }
    .particle:nth-child(15) { left: 65%; animation-delay: 0.7s; animation-duration: 6.8s; }
    .particle:nth-child(16) { left: 75%; animation-delay: 2.7s; animation-duration: 9.2s; }
    .particle:nth-child(17) { left: 85%; animation-delay: 1.2s; animation-duration: 7.2s; }
    .particle:nth-child(18) { left: 95%; animation-delay: 3.8s; animation-duration: 8.5s; }
    .particle:nth-child(19) { left: 12%; animation-delay: 0.9s; animation-duration: 7.9s; }
    .particle:nth-child(20) { left: 88%; animation-delay: 2.9s; animation-duration: 8.9s; }
    
    @keyframes sparkleFloat {
        0% {
            transform: translateY(100vh) scale(0);
            opacity: 0;
        }
        10% {
            opacity: 1;
        }
        90% {
            opacity: 1;
        }
        100% {
            transform: translateY(-100px) scale(1.5);
            opacity: 0;
        }
    }
    
    /* Liquid Glass Panel */
    .glass-panel {
        position: relative;
        z-index: 2;
        background: rgba(255, 255, 255, 0.05);
        backdrop-filter: blur(30px);
        border: 1px solid rgba(212, 175, 55, 0.2);
        border-radius: 30px;
        padding: 80px 60px;
        max-width: 900px;
        margin: 0 auto;
        box-shadow: 
            0 20px 60px rgba(0, 0, 0, 0.5),
            inset 0 1px 0 rgba(255, 255, 255, 0.1),
            0 0 80px rgba(212, 175, 55, 0.1);
        animation: fadeInUp 1.5s ease-out;
    }
    
    @keyframes fadeInUp {
        from {
            opacity: 0;
            transform: translateY(50px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    .hero-title {
        font-family: 'Playfair Display', serif;
        font-size: 4.5rem;
        font-weight: 700;
        color: #ffffff;
        text-align: center;
        margin-bottom: 20px;
        line-height: 1.2;
        text-shadow: 0 4px 20px rgba(212, 175, 55, 0.3);
        letter-spacing: 2px;
    }
    
    .hero-tagline {
        font-family: 'Lato', sans-serif;
        font-size: 1.5rem;
        font-weight: 300;
        color: #d4af37;
        text-align: center;
        margin-bottom: 50px;
        letter-spacing: 3px;
        text-transform: uppercase;
    }
    
    .cta-container {
        display: flex;
        gap: 20px;
        justify-content: center;
        flex-wrap: wrap;
    }
    
    .cta-button {
        font-family: 'Lato', sans-serif;
        padding: 18px 45px;
        font-size: 1.1rem;
        font-weight: 600;
        text-decoration: none;
        border-radius: 50px;
        cursor: pointer;
        transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
        letter-spacing: 1px;
        border: none;
        position: relative;
        overflow: hidden;
    }
    
    .cta-primary {
        background: linear-gradient(135deg, #d4af37 0%, #f4e5a1 50%, #d4af37 100%);
        color: #1a1410;
        box-shadow: 0 10px 30px rgba(212, 175, 55, 0.4);
    }
    
    .cta-primary:hover {
        transform: translateY(-3px);
        box-shadow: 0 15px 40px rgba(212, 175, 55, 0.6);
    }
    
    .cta-secondary {
        background: transparent;
        color: #d4af37;
        border: 2px solid #d4af37;
    }
    
    .cta-secondary:hover {
        background: rgba(212, 175, 55, 0.1);
        transform: translateY(-3px);
        box-shadow: 0 10px 30px rgba(212, 175, 55, 0.3);
    }
    
    /* ========== COLLECTION SHOWCASE ========== */
    .collection-section {
        padding: 120px 40px;
        background: linear-gradient(180deg, #fefcfa 0%, #f5f0eb 100%);
    }
    
    .section-title {
        font-family: 'Playfair Display', serif;
        font-size: 3.5rem;
        font-weight: 600;
        color: #1a1410;
        text-align: center;
        margin-bottom: 20px;
        position: relative;
    }
    
    .section-subtitle {
        font-family: 'Lato', sans-serif;
        font-size: 1.2rem;
        font-weight: 300;
        color: #6b5d52;
        text-align: center;
        margin-bottom: 80px;
        letter-spacing: 2px;
    }
    
    .collection-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
        gap: 40px;
        max-width: 1400px;
        margin: 0 auto;
    }
    
    .jewellery-card {
        position: relative;
        background: linear-gradient(145deg, #ffffff 0%, #fdfbf8 100%);
        border-radius: 25px;
        padding: 30px;
        box-shadow: 
            0 10px 40px rgba(0, 0, 0, 0.08),
            inset 0 1px 0 rgba(255, 255, 255, 0.9),
            0 0 0 1px rgba(212, 175, 55, 0.1);
        transition: all 0.5s cubic-bezier(0.4, 0, 0.2, 1);
        cursor: pointer;
        overflow: hidden;
    }
    
    .jewellery-card::before {
        content: '';
        position: absolute;
        top: -2px;
        left: -2px;
        right: -2px;
        bottom: -2px;
        background: linear-gradient(135deg, #d4af37, #f4e5a1, #d4af37);
        border-radius: 25px;
        opacity: 0;
        transition: opacity 0.5s ease;
        z-index: -1;
    }
    
    .jewellery-card:hover {
        transform: translateY(-10px);
        box-shadow: 
            0 20px 60px rgba(212, 175, 55, 0.25),
            inset 0 1px 0 rgba(255, 255, 255, 1),
            0 0 0 2px rgba(212, 175, 55, 0.4);
    }
    
    .jewellery-card:hover::before {
        opacity: 0.2;
    }
    
    .card-image-container {
        width: 100%;
        height: 280px;
        overflow: hidden;
        border-radius: 15px;
        margin-bottom: 25px;
        background: #f5f0eb;
        position: relative;
    }
    
    .card-image {
        width: 100%;
        height: 100%;
        object-fit: cover;
        transition: transform 0.6s cubic-bezier(0.4, 0, 0.2, 1);
    }
    
    .jewellery-card:hover .card-image {
        transform: scale(1.1);
    }
    
    .card-title {
        font-family: 'Playfair Display', serif;
        font-size: 1.8rem;
        font-weight: 600;
        color: #1a1410;
        margin-bottom: 12px;
    }
    
    .card-description {
        font-family: 'Lato', sans-serif;
        font-size: 1rem;
        font-weight: 300;
        color: #6b5d52;
        line-height: 1.6;
        margin-bottom: 20px;
    }
    
    .card-link {
        font-family: 'Lato', sans-serif;
        font-size: 0.95rem;
        font-weight: 600;
        color: #d4af37;
        text-decoration: none;
        letter-spacing: 1px;
        display: inline-flex;
        align-items: center;
        gap: 8px;
        transition: gap 0.3s ease;
    }
    
    .card-link:hover {
        gap: 15px;
    }
    
    /* ========== TESTIMONIALS CAROUSEL ========== */
    .testimonials-section {
        padding: 120px 40px;
        background: linear-gradient(180deg, #f5f0eb 0%, #fefcfa 100%);
        overflow: hidden;
    }
    
    .carousel-container {
        position: relative;
        width: 100%;
        overflow: hidden;
        margin-top: 60px;
    }
    
    .carousel-track {
        display: flex;
        gap: 30px;
        animation: scrollTestimonials 40s linear infinite;
        width: max-content;
    }
    
    .carousel-track:hover {
        animation-play-state: paused;
    }
    
    @keyframes scrollTestimonials {
        0% {
            transform: translateX(0);
        }
        100% {
            transform: translateX(-50%);
        }
    }
    
    .testimonial-card {
        min-width: 450px;
        background: rgba(255, 255, 255, 0.6);
        backdrop-filter: blur(20px);
        border: 2px solid #d4af37;
        border-radius: 20px;
        padding: 40px 35px;
        box-shadow: 
            0 10px 40px rgba(212, 175, 55, 0.15),
            0 0 60px rgba(212, 175, 55, 0.1);
        position: relative;
    }
    
    .testimonial-card::after {
        content: '❝';
        position: absolute;
        top: -20px;
        left: 20px;
        font-size: 5rem;
        color: #d4af37;
        opacity: 0.3;
        font-family: 'Playfair Display', serif;
    }
    
    .testimonial-text {
        font-family: 'Lato', sans-serif;
        font-size: 1.1rem;
        font-weight: 300;
        color: #2d2419;
        line-height: 1.8;
        margin-bottom: 25px;
        font-style: italic;
    }
    
    .testimonial-author {
        font-family: 'Playfair Display', serif;
        font-size: 1.2rem;
        font-weight: 600;
        color: #1a1410;
        margin-bottom: 5px;
    }
    
    .testimonial-role {
        font-family: 'Lato', sans-serif;
        font-size: 0.9rem;
        font-weight: 300;
        color: #d4af37;
        letter-spacing: 1px;
    }
    
    /* ========== CONTACT FORM ========== */
    .contact-section {
        padding: 120px 40px;
        background: linear-gradient(180deg, #fefcfa 0%, #f5f0eb 100%);
    }
    
    .contact-container {
        max-width: 700px;
        margin: 0 auto;
        background: rgba(255, 255, 255, 0.5);
        backdrop-filter: blur(30px);
        border: 1px solid rgba(212, 175, 55, 0.3);
        border-radius: 30px;
        padding: 60px 50px;
        box-shadow: 
            0 20px 60px rgba(0, 0, 0, 0.08),
            0 0 80px rgba(212, 175, 55, 0.1);
    }
    
    .form-group {
        margin-bottom: 30px;
    }
    
    .form-label {
        font-family: 'Lato', sans-serif;
        font-size: 0.95rem;
        font-weight: 600;
        color: #1a1410;
        display: block;
        margin-bottom: 10px;
        letter-spacing: 1px;
        text-transform: uppercase;
    }
    
    .form-input {
        width: 100%;
        padding: 16px 20px;
        font-family: 'Lato', sans-serif;
        font-size: 1rem;
        color: #1a1410;
        background: rgba(255, 255, 255, 0.8);
        border: 1px solid rgba(212, 175, 55, 0.3);
        border-radius: 12px;
        outline: none;
        transition: all 0.3s ease;
    }
    
    .form-input:focus {
        border-color: #d4af37;
        box-shadow: 0 0 0 3px rgba(212, 175, 55, 0.1);
        background: rgba(255, 255, 255, 1);
    }
    
    .form-textarea {
        min-height: 150px;
        resize: vertical;
    }
    
    .submit-button {
        width: 100%;
        padding: 18px;
        font-family: 'Lato', sans-serif;
        font-size: 1.1rem;
        font-weight: 600;
        color: #1a1410;
        background: linear-gradient(135deg, #d4af37 0%, #f4e5a1 50%, #d4af37 100%);
        border: none;
        border-radius: 50px;
        cursor: pointer;
        transition: all 0.4s ease;
        letter-spacing: 2px;
        text-transform: uppercase;
        box-shadow: 0 10px 30px rgba(212, 175, 55, 0.3);
    }
    
    .submit-button:hover {
        transform: translateY(-2px);
        box-shadow: 0 15px 40px rgba(212, 175, 55, 0.5);
    }
    
    .success-message {
        background: rgba(212, 175, 55, 0.1);
        border: 1px solid #d4af37;
        border-radius: 12px;
        padding: 20px;
        text-align: center;
        font-family: 'Lato', sans-serif;
        color: #1a1410;
        margin-top: 20px;
    }
    
    /* ========== STREAMLIT FORM STYLING ========== */
    /* Style Streamlit input fields to match luxury design */
    .stTextInput > div > div > input,
    .stTextArea > div > div > textarea {
        font-family: 'Lato', sans-serif !important;
        font-size: 1rem !important;
        color: #1a1410 !important;
        background: rgba(255, 255, 255, 0.8) !important;
        border: 1px solid rgba(212, 175, 55, 0.3) !important;
        border-radius: 12px !important;
        padding: 16px 20px !important;
    }
    
    .stTextInput > div > div > input:focus,
    .stTextArea > div > div > textarea:focus {
        border-color: #d4af37 !important;
        box-shadow: 0 0 0 3px rgba(212, 175, 55, 0.1) !important;
        background: rgba(255, 255, 255, 1) !important;
        outline: none !important;
    }
    
    /* Style submit button */
    .stButton > button {
        width: 100% !important;
        padding: 18px !important;
        font-family: 'Lato', sans-serif !important;
        font-size: 1.1rem !important;
        font-weight: 600 !important;
        color: #1a1410 !important;
        background: linear-gradient(135deg, #d4af37 0%, #f4e5a1 50%, #d4af37 100%) !important;
        border: none !important;
        border-radius: 50px !important;
        cursor: pointer !important;
        transition: all 0.4s ease !important;
        letter-spacing: 2px !important;
        text-transform: uppercase !important;
        box-shadow: 0 10px 30px rgba(212, 175, 55, 0.3) !important;
        margin-top: 20px !important;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 15px 40px rgba(212, 175, 55, 0.5) !important;
    }
    
    /* Remove Streamlit form borders and add spacing */
    .stForm {
        border: none !important;
        padding: 0 !important;
    }
    
    /* Add proper spacing between form elements */
    .stTextInput, .stTextArea {
        margin-bottom: 20px !important;
    }
    
    /* Column spacing in form */
    [data-testid="column"] {
        padding: 0 10px !important;
    }
    
    [data-testid="column"]:first-child {
        padding-left: 0 !important;
    }
    
    [data-testid="column"]:last-child {
        padding-right: 0 !important;
    }
    
    /* Style error messages */
    .stAlert {
        background: rgba(212, 175, 55, 0.1) !important;
        border: 1px solid #d4af37 !important;
        border-radius: 12px !important;
        color: #1a1410 !important;
        font-family: 'Lato', sans-serif !important;
        padding: 15px 20px !important;
        margin-top: 15px !important;
    }
    
    /* ========== FOOTER ========== */
    .luxury-footer {
        background: linear-gradient(180deg, #f5f0eb 0%, #fefcfa 100%);
        padding: 80px 40px 40px;
        border-top: 1px solid rgba(212, 175, 55, 0.2);
    }
    
    .footer-content {
        max-width: 1200px;
        margin: 0 auto;
        text-align: center;
    }
    
    .footer-tagline {
        font-family: 'Playfair Display', serif;
        font-size: 1.5rem;
        font-weight: 400;
        color: #1a1410;
        margin-bottom: 30px;
        font-style: italic;
    }
    
    .social-icons {
        display: flex;
        justify-content: center;
        gap: 25px;
        margin-bottom: 40px;
    }
    
    .social-icon {
        width: 45px;
        height: 45px;
        border: 2px solid #d4af37;
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        color: #d4af37;
        text-decoration: none;
        font-size: 1.2rem;
        transition: all 0.3s ease;
        background: rgba(212, 175, 55, 0.05);
    }
    
    .social-icon:hover {
        background: #d4af37;
        color: #fefcfa;
        transform: translateY(-3px);
        box-shadow: 0 8px 20px rgba(212, 175, 55, 0.3);
    }
    
    .footer-divider {
        height: 1px;
        background: linear-gradient(90deg, transparent 0%, rgba(212, 175, 55, 0.3) 50%, transparent 100%);
        margin: 40px 0;
    }
    
    .footer-copyright {
        font-family: 'Lato', sans-serif;
        font-size: 0.9rem;
        font-weight: 300;
        color: #6b5d52;
        letter-spacing: 1px;
    }
    
    /* Responsive Design */
    @media (max-width: 768px) {
        .hero-title {
            font-size: 2.5rem;
        }
        
        .hero-tagline {
            font-size: 1rem;
        }
        
        .glass-panel {
            padding: 50px 30px;
        }
        
        .section-title {
            font-size: 2.5rem;
        }
        
        .collection-grid {
            grid-template-columns: 1fr;
        }
        
        .testimonial-card {
            min-width: 320px;
        }
        
        .contact-container {
            padding: 40px 30px;
        }
    }
</style>
""", unsafe_allow_html=True)

# ========== HERO SECTION ==========
st.markdown('''
<div class="hero-container">
    <div class="particles-layer">
        <div class="particle"></div>
        <div class="particle"></div>
        <div class="particle"></div>
        <div class="particle"></div>
        <div class="particle"></div>
        <div class="particle"></div>
        <div class="particle"></div>
        <div class="particle"></div>
        <div class="particle"></div>
        <div class="particle"></div>
        <div class="particle"></div>
        <div class="particle"></div>
        <div class="particle"></div>
        <div class="particle"></div>
        <div class="particle"></div>
        <div class="particle"></div>
        <div class="particle"></div>
        <div class="particle"></div>
        <div class="particle"></div>
        <div class="particle"></div>
    </div>
    <div class="glass-panel">
        <h1 class="hero-title">Eclat Jewellery</h1>
        <p class="hero-tagline">Where Brilliance Meets Eternity</p>
        <div class="cta-container">
            <a href="#collection" class="cta-button cta-primary">Explore Collection</a>
            <a href="#contact" class="cta-button cta-secondary">Book Appointment</a>
        </div>
    </div>
</div>
''', unsafe_allow_html=True)

# ========== COLLECTION SHOWCASE ==========
st.markdown('''
<div id="collection" class="collection-section">
    <h2 class="section-title">Exquisite Collections</h2>
    <p class="section-subtitle">Handcrafted masterpieces that tell your unique story</p>
    
    <div class="collection-grid">
        <div class="jewellery-card">
            <div class="card-image-container">
                <img src="https://images.unsplash.com/photo-1605100804763-247f67b3557e?w=800&h=600&fit=crop" 
                     alt="Luxury Diamond Rings" class="card-image">
            </div>
            <h3 class="card-title">Diamond Rings</h3>
            <p class="card-description">
                Symbols of eternal love, crafted with precision. Each diamond is meticulously selected 
                for its brilliance and fire, set in platinum and 18k gold.
            </p>
            <a href="#contact" class="card-link">Discover More &rarr;</a>
        </div>
        
        <div class="jewellery-card">
            <div class="card-image-container">
                <img src="https://images.unsplash.com/photo-1599643478518-a784e5dc4c8f?w=800&h=600&fit=crop" 
                     alt="Elegant Gold Necklaces" class="card-image">
            </div>
            <h3 class="card-title">Statement Necklaces</h3>
            <p class="card-description">
                Timeless elegance meets contemporary design. Our necklaces feature rare gemstones 
                and intricate metalwork that captivates every gaze.
            </p>
            <a href="#contact" class="card-link">Discover More &rarr;</a>
        </div>
        
        <div class="jewellery-card">
            <div class="card-image-container">
                <img src="https://images.unsplash.com/photo-1611591437281-460bfbe1220a?w=800&h=600&fit=crop" 
                     alt="Luxury Bracelets" class="card-image">
            </div>
            <h3 class="card-title">Luxury Bracelets</h3>
            <p class="card-description">
                Delicate yet bold, our bracelets are designed to adorn your wrist with grace. 
                From minimalist bands to ornate bangles studded with precious stones.
            </p>
            <a href="#contact" class="card-link">Discover More &rarr;</a>
        </div>
        
        <div class="jewellery-card">
            <div class="card-image-container">
                <img src="https://images.unsplash.com/photo-1535632066927-ab7c9ab60908?w=800&h=600&fit=crop" 
                     alt="Designer Earrings" class="card-image">
            </div>
            <h3 class="card-title">Designer Earrings</h3>
            <p class="card-description">
                Frame your face with sophistication. Our earring collection ranges from 
                classic studs to dramatic chandelier pieces that make a statement.
            </p>
            <a href="#contact" class="card-link">Discover More &rarr;</a>
        </div>
    </div>
</div>
''', unsafe_allow_html=True)

# ========== TESTIMONIALS CAROUSEL ==========
testimonials_data = [
    {
        "text": "The craftsmanship is absolutely breathtaking. My engagement ring is not just jewellery, it's a work of art that I'll treasure forever.",
        "author": "Sophia Laurent",
        "role": "Bride, Paris"
    },
    {
        "text": "Éclat transformed my vision into reality. The attention to detail and the quality of gemstones exceeded all my expectations.",
        "author": "Isabella Chen",
        "role": "Collector, Singapore"
    },
    {
        "text": "From the first consultation to the final piece, the experience was nothing short of extraordinary. True luxury in every sense.",
        "author": "Aria Williams",
        "role": "Entrepreneur, New York"
    },
    {
        "text": "I've purchased jewellery from around the world, but nothing compares to the elegance and uniqueness of Éclat's designs.",
        "author": "Olivia Martinez",
        "role": "Fashion Designer, Milan"
    },
    {
        "text": "The necklace I commissioned became the centerpiece of my entire collection. Absolutely magnificent craftsmanship.",
        "author": "Emma Thompson",
        "role": "Art Curator, London"
    }
]

# Duplicate testimonials for seamless loop
testimonials_html = ""
for _ in range(2):  # Create two sets for infinite scroll effect
    for testimonial in testimonials_data:
        testimonials_html += f"""
        <div class="testimonial-card">
            <p class="testimonial-text">{testimonial['text']}</p>
            <p class="testimonial-author">{testimonial['author']}</p>
            <p class="testimonial-role">{testimonial['role']}</p>
        </div>
        """

st.markdown(f"""
<div class="testimonials-section">
    <h2 class="section-title">Cherished by Connoisseurs</h2>
    <p class="section-subtitle">Stories from our distinguished clientele</p>
    
    <div class="carousel-container">
        <div class="carousel-track">
            {testimonials_html}
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# ========== CONTACT FORM ==========
st.markdown("""
<div id="contact" class="contact-section">
    <h2 class="section-title">Begin Your Journey</h2>
    <p class="section-subtitle">Let us craft something extraordinary for you</p>
    <div class="contact-container">
""", unsafe_allow_html=True)

# Form handling with Streamlit
with st.form("contact_form", clear_on_submit=True):
    col1, col2 = st.columns([1, 1])
    
    with col1:
        name = st.text_input("Name", placeholder="Your Name", key="name", label_visibility="collapsed")
    
    with col2:
        email = st.text_input("Email", placeholder="Email Address", key="email", label_visibility="collapsed")
    
    message = st.text_area("Message", placeholder="Tell us about your vision...", height=150, key="message", label_visibility="collapsed")
    
    submitted = st.form_submit_button("Send Message", use_container_width=True)
    
    if submitted:
        if name and email and message:
            st.markdown("""
            <div class="success-message">
                <p style="margin: 0; font-size: 1.1rem; font-weight: 600;">✨ Thank you for reaching out!</p>
                <p style="margin: 10px 0 0 0; font-size: 0.95rem;">
                    Our master jewellers will contact you within 24 hours to discuss your bespoke piece.
                </p>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.error("Please fill in all fields to continue.")

st.markdown("</div></div>", unsafe_allow_html=True)

# ========== LUXURY FOOTER ==========
st.markdown("""
<div class="luxury-footer">
    <div class="footer-content">
        <p class="footer-tagline">Crafted with passion. Worn with pride.</p>
        
        <div class="social-icons">
            <a href="#" class="social-icon">📘</a>
            <a href="#" class="social-icon">📷</a>
            <a href="#" class="social-icon">🐦</a>
            <a href="#" class="social-icon">📌</a>
        </div>
        
        <div class="footer-divider"></div>
        
        <p class="footer-copyright">
            © 2025 Éclat Jewellery. All Rights Reserved. | Designed with Excellence
        </p>
    </div>
</div>
""", unsafe_allow_html=True)
