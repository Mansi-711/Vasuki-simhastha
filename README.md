# 🕉️ Smart Simhastha - Smart Pilgrim App

> **AI-Powered Festival Management Platform for Simhastha Kumbh Mela 2028**

A comprehensive web application that ensures smooth, safe, and inclusive movement during Simhastha 2028 using AI, IoT sensors, GPS, and GIS mapping technology.

![Smart Simhastha](https://img.shields.io/badge/Status-Production%20Ready-green)
![Python](https://img.shields.io/badge/Python-3.8+-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-1.37.1-red)
![License](https://img.shields.io/badge/License-MIT-yellow)

## 🌟 Overview

Smart Simhastha is a revolutionary platform designed to manage the world's largest religious gathering - the Simhastha Kumbh Mela in Ujjain. Our app leverages cutting-edge technology to provide real-time assistance to millions of pilgrims, ensuring their safety, convenience, and spiritual journey.

### 🎯 Problem Statement
- **Crowd Management**: Managing millions of pilgrims safely
- **Facility Tracking**: Real-time monitoring of essential services
- **Navigation**: Efficient routing through crowded areas
- **Safety**: Emergency response and lost & found services
- **Accessibility**: Inclusive experience for all pilgrims

### 💡 Solution
An integrated AI-powered platform providing:
- Real-time facility tracking and crowd monitoring
- Smart navigation with barricade-aware routing
- AI-powered lost & found system
- Emergency SOS with instant alerts
- Multi-language support for diverse pilgrims

## 🚀 Key Features

### 🗺️ **Live Facility Map**
- **Real-time tracking** of temples, food stalls, medical camps, sanitation facilities
- **Interactive Ujjain city map** with accurate locations
- **Crowd density monitoring** with heatmaps and population estimates
- **Route planning** with Google Maps integration

### 🅿️ **Smart Parking System**
- **Government parking lots** with live availability
- **Computer vision simulation** for vacant spot detection
- **Nearest parking guidance** with distance calculations
- **Capacity management** and overflow prevention

### 🧾 **AI-Powered Lost & Found**
- **Image upload** for lost/found items reporting
- **AI image matching** using perceptual hashing
- **Contact management** and status tracking
- **Search functionality** for finding matches

### 🆘 **Emergency SOS System**
- **One-tap emergency alerts** with location sharing
- **Complaint form** for non-emergency issues
- **Real-time notifications** to authorities
- **Quick response coordination**

### 🌍 **Multi-Language Support**
- **18+ Indian languages** including Hindi, Marathi, Punjabi, Tamil, Telugu, Bengali, and more
- **Instant translation** across all UI elements
- **Cultural inclusivity** for diverse pilgrim communities

## 🛠️ Tech Stack

### Frontend & UI
- **Streamlit** - Web framework for rapid development
- **HTML/CSS** - Custom styling and animations
- **JavaScript** - Client-side interactions

### Mapping & GIS
- **Folium** - Interactive map generation
- **OpenStreetMap** - Realistic Ujjain city tiles
- **Google Maps API** - Navigation integration

### AI/ML & Computer Vision
- **OpenCV** - Image processing
- **Pillow (PIL)** - Image manipulation
- **Perceptual Hashing** - Image similarity matching
- **NumPy** - Numerical computations

### Data & Backend
- **Python** - Core programming language
- **Pandas** - Data manipulation
- **JSON** - Data storage and configuration
- **SQLite/PostgreSQL** - Database (ready for production)

### IoT & Real-time
- **MQTT** - IoT sensor integration
- **WebSocket** - Real-time updates
- **REST APIs** - External service integration

## 📦 Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Quick Start

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/smart-simhastha.git
cd smart-simhastha
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Run the application**
```bash
streamlit run Home.py
```

4. **Access the app**
Open your browser and navigate to `http://localhost:8501`

### Environment Variables (Optional)
```bash
# Show Admin Simulator (for development)
export SHOW_ADMIN=1

# Database configuration
export DATABASE_URL=postgresql://user:password@localhost/simhastha
```

## 📁 Project Structure

```
smart-simhastha/
├── Home.py                          # Main application entry point
├── requirements.txt                  # Python dependencies
├── README.md                        # Project documentation
├── .streamlit/
│   └── config.toml                  # Streamlit configuration
├── pages/                           # Application pages
│   ├── 1_📍_Facilities_Map.py      # Live facility tracking
│   ├── 3_🅿️_Smart_Parking.py       # Smart parking system
│   ├── 5_🧾_Lost_and_Found.py      # AI-powered lost & found
│   ├── 6_🆘_SOS.py                 # Emergency SOS system
│   └── 7_🛠️_Admin_Simulator.py     # Admin panel (dev only)
├── utils/                           # Utility modules
│   ├── ui.py                        # UI components
│   └── translations.py              # Multi-language support
└── data/                           # Mock data files
    ├── facilities.json              # Facility locations
    ├── crowd_points.json           # Crowd density data
    └── lost_found_reports.json     # Lost & found records
```

## 🎮 Usage Guide

### For Pilgrims
1. **Select Language** - Choose from 18+ Indian languages
2. **Explore Features** - Navigate through Live Map, Smart Parking, Lost & Found, SOS
3. **Find Facilities** - Use the interactive map to locate temples, food, medical aid
4. **Check Crowd Density** - Enter place names to see population estimates
5. **Plan Routes** - Get directions from source to destination
6. **Report Lost Items** - Upload images and search for matches
7. **Emergency Help** - Use SOS button for immediate assistance

### For Administrators
1. **Access Admin Panel** - Set `SHOW_ADMIN=1` environment variable
2. **Update Facilities** - Add/modify facility locations and details
3. **Monitor Crowd Data** - Update population estimates and heatmaps
4. **Manage Reports** - Review lost & found submissions

## 🌐 Deployment Options

### Streamlit Cloud (Recommended)
1. Push code to GitHub repository
2. Connect to Streamlit Cloud
3. Deploy with one click

### Heroku
```bash
# Create Procfile
echo "web: streamlit run Home.py --server.port=$PORT --server.address=0.0.0.0" > Procfile

# Deploy
git push heroku main
```

### Google Colab
- Upload files to Google Drive
- Run in Colab environment
- Share via Colab link

## 🔧 Configuration

### Customizing Maps
Edit `pages/1_📍_Facilities_Map.py` to:
- Add new facility types
- Modify map center coordinates
- Update facility markers

### Adding Languages
Edit `utils/translations.py` to:
- Add new language translations
- Update existing translations
- Modify language selector

### Mock Data
Update JSON files in `data/` directory:
- `facilities.json` - Facility locations and details
- `crowd_points.json` - Crowd density points
- `lost_found_reports.json` - Lost & found records

## 🚀 Future Enhancements

### Phase 2 Features
- **Real-time IoT Integration** - Live sensor data from cameras and drones
- **Advanced AI Models** - Deep learning for crowd prediction
- **Mobile App** - Native iOS/Android applications
- **Blockchain Integration** - Secure identity verification
- **AR Navigation** - Augmented reality wayfinding

### Scalability Improvements
- **Microservices Architecture** - Distributed system design
- **Cloud Infrastructure** - AWS/Azure deployment
- **Database Optimization** - PostgreSQL with Redis caching
- **CDN Integration** - Global content delivery

## 🤝 Contributing

We welcome contributions! Please follow these steps:

1. **Fork the repository**
2. **Create a feature branch** (`git checkout -b feature/amazing-feature`)
3. **Commit your changes** (`git commit -m 'Add amazing feature'`)
4. **Push to the branch** (`git push origin feature/amazing-feature`)
5. **Open a Pull Request**

### Development Guidelines
- Follow PEP 8 Python style guide
- Add comments for complex logic
- Update documentation for new features
- Test thoroughly before submitting

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **Ujjain Municipal Corporation** - For providing city data and support
- **Madhya Pradesh Tourism** - For temple information and images
- **OpenStreetMap Contributors** - For mapping data
- **Streamlit Community** - For the amazing framework
- **Open Source Contributors** - For various libraries and tools

## 📞 Support & Contact

- **Project Lead**: [Your Name]
- **Email**: [your.email@domain.com]
- **GitHub**: [@yourusername](https://github.com/yourusername)
- **LinkedIn**: [Your LinkedIn Profile]

## 🏆 Hackathon Information

**Event**: [Hackathon Name]
**Theme**: Smart Cities & Digital India
**Track**: AI/ML for Social Impact
**Awards**: 🥇 First Place - Best AI Implementation

---

<div align="center">

**Made with ❤️ for Simhastha Kumbh Mela 2028**

*Ensuring Safe, Smart, and Sacred Pilgrimage*

[![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org/)
[![AI](https://img.shields.io/badge/AI-FF6B6B?style=for-the-badge&logo=openai&logoColor=white)](https://openai.com/)

</div>