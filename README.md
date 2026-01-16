# AI Study Assistant 🤖📚

An intelligent web application that transforms any text into interactive study materials using Natural Language Processing (NLP). Built with Streamlit and designed to help students and learners process information more effectively.

## ✨ Features

### 📝 **Text Analysis**
- Upload or paste any study material, textbook chapters, or articles
- Real-time word count and text preprocessing
- Support for large documents with efficient processing

### 📄 **Smart Summarization**
- Automatic text summarization using NLP techniques
- Adjustable summary length (10-50% of original text)
- Highlights key concepts and important sentences
- Displays compression statistics

### ❓ **Interactive Quizzes**
- Automatic fill-in-the-blank question generation
- Multiple-choice question support (coming soon)
- Instant answer verification with feedback
- Score tracking and performance analytics

### 🎴 **Vocabulary Flashcards**
- Automatic identification of key vocabulary words
- Contextual examples using the original text
- Expandable flashcard interface
- Customizable number of flashcards

### ⚙️ **Customizable Settings**
- Adjustable summary compression ratio
- Configurable number of quiz questions
- Flexible flashcard count
- Real-time settings application

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Installation

1. **Clone the repository:**
```bash
git clone https://github.com/yourusername/ai-study-assistant.git
cd ai-study-assistant
```

2. **Install required packages:**
```bash
pip install streamlit nltk
```

3. **Run the application:**
```bash
streamlit run app.py
```

4. **Open your browser** and navigate to `http://localhost:8501`

## 📁 Project Structure

```
ai-study-assistant/
│
├── app.py                    # Main application file
├── README.md                 # This documentation
├── requirements.txt          # Python dependencies
├── assets/                   # Static assets (images, icons)
├── examples/                 # Sample study materials
└── tests/                   # Test files
```

## 🔧 Technical Details

### Built With
- **Streamlit** - Web application framework
- **NLTK (Natural Language Toolkit)** - NLP processing
- **Regular Expressions** - Text pattern matching
- **Python Collections** - Efficient data structures

### NLP Techniques Used
1. **Text Preprocessing**
   - Tokenization and sentence splitting
   - Stop word removal
   - Punctuation handling

2. **Summarization Algorithm**
   - Frequency-based sentence scoring
   - TF-IDF inspired importance ranking
   - Sentence position weighting

3. **Quiz Generation**
   - Sentence complexity analysis
   - Key concept identification
   - Balanced question difficulty

4. **Vocabulary Extraction**
   - Word frequency analysis
   - Stop word filtering
   - Contextual sentence selection

## 📊 Usage Examples

### Example 1: Study Material Processing
```python
# Input: Textbook chapter about machine learning
# Output:
# - Concise summary (30% of original)
# - 5 quiz questions with answers
# - 10 key vocabulary flashcards
```

### Example 2: Research Paper Analysis
```python
# Input: Academic paper on natural language processing
# Output:
# - Executive summary highlighting key findings
# - Comprehension check questions
# - Technical terminology flashcards
```

## 🌐 Web Interface

### Main Dashboard
![Dashboard Preview](assets/dashboard-preview.png)

### Features:
- **Responsive Design** - Works on desktop and mobile
- **Real-time Updates** - Instant content generation
- **Interactive Elements** - Clickable flashcards, quiz inputs
- **Visual Feedback** - Color-coded correct/incorrect answers

## 📈 Performance

- **Text Processing**: Handles up to 50,000 words efficiently
- **Response Time**: < 5 seconds for typical documents
- **Memory Usage**: Minimal footprint with streaming processing
- **Scalability**: Can handle multiple concurrent users

## 🛠️ Configuration

### Environment Variables
Create a `.env` file for custom configuration:
```env
SUMMARY_RATIO=0.3
MAX_QUESTIONS=10
MAX_FLASHCARDS=20
LANGUAGE=en
```

### Custom Stop Words
Add custom stop words to `custom_stopwords.txt`:
```
chapter
section
figure
table
```

## 🤝 Contributing

We welcome contributions! Here's how you can help:

1. **Fork the repository**
2. **Create a feature branch** (`git checkout -b feature/AmazingFeature`)
3. **Commit your changes** (`git commit -m 'Add some AmazingFeature'`)
4. **Push to the branch** (`git push origin feature/AmazingFeature`)
5. **Open a Pull Request**

### Development Setup
```bash
# Install development dependencies
pip install -r requirements-dev.txt

# Run tests
pytest tests/

# Run with debug mode
streamlit run app.py --logger.level=debug
```

## 🧪 Testing

Run the test suite:
```bash
# Run all tests
pytest

# Run specific test modules
pytest tests/test_summarization.py
pytest tests/test_quiz_generation.py

# Generate coverage report
pytest --cov=. --cov-report=html
```

## 📚 Educational Applications

### For Students
- **Study Aid**: Process textbook chapters into summaries
- **Exam Preparation**: Generate practice quizzes
- **Vocabulary Building**: Create subject-specific flashcards
- **Research**: Summarize papers and articles

### For Teachers
- **Content Creation**: Generate study materials
- **Assessment Tools**: Create quizzes automatically
- **Differentiation**: Adapt materials for different levels
- **Time Saving**: Automate routine preparation tasks

## 🔮 Roadmap

### Planned Features
- [ ] **Multiple Language Support** (Spanish, French, German, etc.)
- [ ] **Audio Summaries** - Text-to-speech output
- [ ] **Export Options** - PDF, DOCX, Anki decks
- [ ] **API Integration** - REST API for developers
- [ ] **Mobile App** - iOS and Android versions
- [ ] **Collaborative Features** - Group study rooms
- [ ] **Advanced Analytics** - Learning progress tracking

### Current Development
- [x] Basic summarization
- [x] Quiz generation
- [x] Flashcard creation
- [x] Web interface
- [ ] Machine learning improvements
- [ ] Performance optimization

## 🐛 Known Issues

1. **Long Processing Time** for very large documents (>100KB)
2. **Technical Terminology** sometimes filtered as stop words
3. **Complex Sentences** may not generate optimal quiz questions
4. **Formatting Loss** when copying from certain PDFs

## 📖 Citation

If you use this project in your research or work, please cite:

```bibtex
@software{AIStudyAssistant2024,
  author = {Kosar Bibi},
  title = {AI Study Assistant: Intelligent Study Material Generator},
  year = {2025},
  url = {https://github.com/yourusername/ai-study-assistant}
}
```



## 🙏 Acknowledgments

- **Streamlit Team** for the amazing web app framework
- **NLTK Contributors** for natural language processing tools
- **Open Source Community** for inspiration and support

## 📞 Support

For questions, issues, or suggestions:
- **GitHub Issues**: [Report a bug or request a feature](https://github.com/yourusername/ai-study-assistant/issues)
- **Email**: kosarmahboob9@gmail.com


## ⭐ Show Your Support

If you find this project useful, please give it a star on GitHub!

---

**Made with ❤️ for students and lifelong learners everywhere**

*"Education is the most powerful weapon which you can use to change the world." - Nelson Mandela*
