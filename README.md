# 💎 Éclat Jewellery - Ultra-Luxury Landing Page

An immersive, cinematic Streamlit-based jewellery landing page featuring liquid-glass aesthetics, animated golden particles, and high-end boutique visual design.

## ✨ Features

### 🎭 Immersive Hero Section
- Full-screen liquid glass panel with frosted translucent effects
- 20 animated golden sparkle particles floating beneath the glass
- Elegant serif + modern sans typography combination
- Smooth fade-in animations with parallax movement
- Dual CTA buttons with metallic gold gradients

### 💍 Interactive Jewellery Showcase
- Four premium collections: Rings, Necklaces, Bracelets, Earrings
- Skeuomorphic luxury cards with soft highlights and beveling
- Hover effects: card lift, gold glow border, image zoom
- High-quality editorial-style imagery
- Professional descriptions for each category

### 🌟 Animated Testimonial Carousel
- Auto-scrolling horizontal testimonials (infinite loop)
- Gold-framed liquid-glass testimonial cards
- Slow, luxurious scrolling animation
- Pause on hover for user interaction
- Elegant quote styling and signatures

### 📧 Minimalist Contact Form
- Refined form with liquid glass container
- Gold-accented submit button with hover effects
- Form validation and success messaging
- No map or address - pure elegance

### 🏛️ Luxury Footer
- Champagne gold to ivory gradient
- Social icons as gold outline circles
- Soft-glow dividers
- Refined microcopy: "Crafted with passion. Worn with pride."

## 🎨 Design System

**Color Palette:**
- Gold: `#d4af37`
- Champagne: `#f4e5a1`
- Pearl White: `#fefcfa`
- Ivory: `#f5f0eb`
- Dark Espresso: `#1a1410`
- Warm Gray: `#6b5d52`

**Typography:**
- Headings: Playfair Display (Elegant Serif)
- Body: Lato (Modern Luxury Sans)

**Effects:**
- Glassmorphism with backdrop-filter blur
- CSS keyframe animations for sparkles
- Smooth cubic-bezier transitions
- Soft shadows and glows

## 🚀 Installation & Setup

### Prerequisites
- Python 3.8+
- pip package manager

### Quick Start

1. **Install dependencies:**
```bash
pip install -r requirements.txt
```

2. **Run the application:**
```bash
streamlit run app.py
```

3. **Open in browser:**
The app will automatically open at `http://localhost:8501`

## 📁 Project Structure

```
Streamlit_Springboard/
│
├── app.py              # Main Streamlit application
├── requirements.txt    # Python dependencies
└── README.md          # Project documentation
```

## 🎯 Technical Highlights

- **Custom CSS Animations**: 20+ keyframe animations for particles, fades, and hover effects
- **Responsive Design**: Fully responsive with mobile breakpoints
- **Performance**: Optimized animations with CSS transforms
- **Accessibility**: Proper contrast ratios and semantic HTML
- **Browser Support**: Modern browsers (Chrome, Firefox, Safari, Edge)

## 🎨 Customization

### Change Color Scheme
Edit the CSS variables in the `<style>` block:
```css
/* Primary Gold */
#d4af37 → Your color

/* Background Gradients */
linear-gradient(...) → Your gradients
```

### Modify Animations
Adjust animation speeds in keyframes:
```css
animation: sparkleFloat 8s infinite ease-in-out;
                        ↑ Change duration
```

### Update Content
Replace image URLs and text in the HTML sections:
- Hero tagline
- Collection descriptions
- Testimonials
- Footer microcopy

## 🌟 Sections Breakdown

| Section | Key Features |
|---------|-------------|
| **Hero** | Liquid glass, 20 particles, dual CTAs |
| **Collection** | 4 categories, hover effects, high-quality images |
| **Testimonials** | Auto-scroll, 5 testimonials, infinite loop |
| **Contact** | Minimal form, validation, success state |
| **Footer** | Social icons, divider, copyright |

## 🔧 Technologies Used

- **Streamlit** - Web framework
- **HTML5** - Structure
- **CSS3** - Styling & animations
- **Google Fonts** - Typography (Playfair Display, Lato)
- **Unsplash** - High-quality stock images

## 📱 Responsive Breakpoints

- Desktop: > 768px
- Mobile: ≤ 768px

## 🎭 Animation Details

### Sparkle Float
- Duration: 6-9 seconds per particle
- Direction: Bottom to top
- Stagger: 20 particles with varied delays
- Effect: Fade in/out with scale transform

### Card Hover
- Lift: 10px translateY
- Glow: Gold box-shadow expansion
- Image: 1.1x scale zoom
- Timing: 0.5s cubic-bezier

### Carousel Scroll
- Duration: 40 seconds full cycle
- Direction: Left to right
- Seamless: Duplicated testimonials
- Pausable: Hover to stop

## 🚀 Deployment

### Streamlit Cloud
```bash
# Push to GitHub and connect via Streamlit Cloud
https://streamlit.io/cloud
```

### Local Deployment
```bash
streamlit run app.py --server.port 8501
```

## 📝 License

This project is created for demonstration purposes. Images are sourced from Unsplash (free to use).

## 🤝 Support

For issues or questions, please open an issue in the repository.

---

**Crafted with passion. Built with precision.** ✨
