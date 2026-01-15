import streamlit as st
import re
import random
from collections import Counter
import nltk
from nltk.corpus import stopwords

# Download stopwords if not already downloaded
try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords')

# Set page configuration
st.set_page_config(
    page_title="AI Study Assistant",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .feature-header {
        color: #ff6b6b;
        border-bottom: 2px solid #ff6b6b;
        padding-bottom: 0.5rem;
    }
    .summary-box {
        background-color: #f0f2f6;
        padding: 1.5rem;
        border-radius: 10px;
        border-left: 5px solid #1f77b4;
        margin: 1rem 0;
    }
    .quiz-box {
        background-color: #fff3cd;
        padding: 1.5rem;
        border-radius: 10px;
        border-left: 5px solid #ffc107;
        margin: 1rem 0;
    }
    .flashcard {
        background-color: #d1ecf1;
        padding: 1.5rem;
        border-radius: 10px;
        border-left: 5px solid #17a2b8;
        margin: 1rem 0;
        cursor: pointer;
    }
    .word-count {
        background-color: #e9ecef;
        padding: 0.5rem 1rem;
        border-radius: 20px;
        font-size: 0.9rem;
        display: inline-block;
        margin: 0.5rem 0;
    }
    .correct-answer {
        color: #28a745;
        font-weight: bold;
        background-color: #d4edda;
        padding: 0.5rem;
        border-radius: 5px;
        margin-top: 0.5rem;
    }
    .incorrect-answer {
        color: #dc3545;
        font-weight: bold;
        background-color: #f8d7da;
        padding: 0.5rem;
        border-radius: 5px;
        margin-top: 0.5rem;
    }
    .setting-changed {
        background-color: #fff3cd;
        padding: 0.5rem;
        border-radius: 5px;
        border-left: 3px solid #ffc107;
        margin: 0.5rem 0;
    }
</style>
""", unsafe_allow_html=True)

class AIStudyAssistant:
    def __init__(self):
        self.stop_words = set(stopwords.words('english'))
    
    def preprocess_text(self, text):
        """Clean and preprocess the input text"""
        # Remove extra whitespace and newlines
        text = re.sub(r'\s+', ' ', text).strip()
        return text
    
    def split_into_sentences(self, text):
        """Split text into sentences using regex"""
        sentences = re.split(r'[.!?]+', text)
        sentences = [s.strip() for s in sentences if len(s.strip()) > 10]
        return sentences
    
    def split_into_words(self, text):
        """Split text into words, removing punctuation"""
        words = re.findall(r'\b[a-zA-Z]+\b', text.lower())
        return words
    
    def summarize_text(self, text, summary_ratio=0.3):
        """Generate summary by extracting most important sentences"""
        try:
            # Preprocess text
            text = self.preprocess_text(text)
            
            # Split into sentences and words
            sentences = self.split_into_sentences(text)
            words = self.split_into_words(text)
            
            if len(sentences) < 3:
                return "Text is too short to generate a meaningful summary. Please provide longer text."
            
            # Calculate word frequencies (excluding stop words)
            word_freq = Counter([word for word in words if word not in self.stop_words and len(word) > 2])
            
            if not word_freq:
                return "Unable to generate summary. Text may not contain enough meaningful words."
            
            # Score sentences based on word frequencies
            sentence_scores = {}
            for i, sentence in enumerate(sentences):
                sentence_words = self.split_into_words(sentence)
                score = sum(word_freq[word] for word in sentence_words if word in word_freq)
                sentence_scores[i] = score
            
            # Select top sentences for summary
            num_sentences = max(2, int(len(sentences) * summary_ratio))
            top_sentences = sorted(sentence_scores, key=sentence_scores.get, reverse=True)[:num_sentences]
            top_sentences.sort()  # Maintain original order
            
            # Generate summary
            summary = ' '.join([sentences[i] for i in top_sentences])
            return summary + "."
            
        except Exception as e:
            return f"Error generating summary: {str(e)}"
    
    def generate_quiz(self, text, num_questions=5):
        """Generate fill-in-the-blank quiz questions"""
        try:
            text = self.preprocess_text(text)
            sentences = self.split_into_sentences(text)
            
            # Filter sentences that are good for quizzes (not too short/long)
            quiz_sentences = []
            for sentence in sentences:
                words = sentence.split()
                if 6 <= len(words) <= 25:  # Reasonable length for quizzes
                    quiz_sentences.append(sentence)
            
            if not quiz_sentences:
                return [], "No suitable sentences found for quiz generation. Try longer text with more complete sentences."
            
            # Select random sentences for quiz
            selected_sentences = random.sample(quiz_sentences, min(num_questions, len(quiz_sentences)))
            
            quiz_questions = []
            for sentence in selected_sentences:
                words = sentence.split()
                if len(words) > 5:
                    # Choose a word that's not a stop word and not too short
                    middle_index = len(words) // 2
                    answer_word = words[middle_index]
                    
                    # Ensure answer word is meaningful
                    if (answer_word.lower() not in self.stop_words and 
                        len(answer_word) > 3 and 
                        re.match(r'^[a-zA-Z]+$', answer_word)):
                        
                        blank_sentence = ' '.join(words[:middle_index] + ['_____'] + words[middle_index+1:])
                        quiz_questions.append({
                            'question': blank_sentence + ('' if sentence.endswith(('.', '!', '?')) else '.'),
                            'answer': answer_word
                        })
            
            return quiz_questions, None
            
        except Exception as e:
            return [], f"Error generating quiz: {str(e)}"
    
    def create_flashcards(self, text, max_cards=10):
        """Create flashcards with important words and example sentences"""
        try:
            text = self.preprocess_text(text)
            words = self.split_into_words(text)
            sentences = self.split_into_sentences(text)
            
            # Get important words (excluding stop words and short words)
            important_words = [word for word in words 
                             if word not in self.stop_words 
                             and len(word) > 3 
                             and word.isalpha()]
            
            # Count frequency and get most common words
            word_freq = Counter(important_words)
            common_words = [word for word, freq in word_freq.most_common(max_cards * 2)]
            
            flashcards = []
            used_sentences = set()
            
            for word in common_words[:max_cards]:
                # Find a sentence containing this word
                for sentence in sentences:
                    if (word in sentence.lower() and 
                        len(sentence.split()) >= 5 and 
                        sentence not in used_sentences):
                        
                        flashcards.append({
                            'word': word.capitalize(),
                            'sentence': sentence
                        })
                        used_sentences.add(sentence)
                        break
            
            return flashcards, None
            
        except Exception as e:
            return [], f"Error creating flashcards: {str(e)}"

def initialize_session_state():
    """Initialize all session state variables"""
    # Display flags
    if 'show_quiz' not in st.session_state:
        st.session_state.show_quiz = False
    if 'show_summary' not in st.session_state:
        st.session_state.show_summary = False
    if 'show_flashcards' not in st.session_state:
        st.session_state.show_flashcards = False
    
    # Content storage
    if 'current_text' not in st.session_state:
        st.session_state.current_text = ""
    if 'generated_summary' not in st.session_state:
        st.session_state.generated_summary = None
    if 'quiz_questions' not in st.session_state:
        st.session_state.quiz_questions = []
    if 'flashcards' not in st.session_state:
        st.session_state.flashcards = []
    
    # Settings
    if 'summary_ratio' not in st.session_state:
        st.session_state.summary_ratio = 0.3
    if 'num_quiz_questions' not in st.session_state:
        st.session_state.num_quiz_questions = 5
    if 'num_flashcards' not in st.session_state:
        st.session_state.num_flashcards = 10
    
    # Quiz state
    if 'quiz_submitted' not in st.session_state:
        st.session_state.quiz_submitted = False
    if 'settings_changed' not in st.session_state:
        st.session_state.settings_changed = False

def handle_settings_change():
    """Detect if settings have changed and mark for regeneration"""
    current_settings = {
        'summary_ratio': st.session_state.summary_ratio,
        'num_quiz_questions': st.session_state.num_quiz_questions,
        'num_flashcards': st.session_state.num_flashcards
    }
    
    # Check if settings are different from what was used to generate current content
    if (st.session_state.show_summary and st.session_state.generated_summary and 
        st.session_state.summary_ratio != getattr(st.session_state, 'last_summary_ratio', None)):
        st.session_state.settings_changed = True
        st.session_state.last_summary_ratio = st.session_state.summary_ratio
    
    elif (st.session_state.show_quiz and st.session_state.quiz_questions and 
          st.session_state.num_quiz_questions != getattr(st.session_state, 'last_num_quiz_questions', None)):
        st.session_state.settings_changed = True
        st.session_state.last_num_quiz_questions = st.session_state.num_quiz_questions
    
    elif (st.session_state.show_flashcards and st.session_state.flashcards and 
          st.session_state.num_flashcards != getattr(st.session_state, 'last_num_flashcards', None)):
        st.session_state.settings_changed = True
        st.session_state.last_num_flashcards = st.session_state.num_flashcards

def regenerate_content(assistant):
    """Regenerate content based on new settings"""
    if not st.session_state.current_text.strip():
        return
    
    try:
        if st.session_state.show_summary:
            with st.spinner("🔄 Updating summary with new settings..."):
                summary = assistant.summarize_text(
                    st.session_state.current_text, 
                    st.session_state.summary_ratio
                )
                st.session_state.generated_summary = summary
                st.session_state.last_summary_ratio = st.session_state.summary_ratio
        
        elif st.session_state.show_quiz:
            with st.spinner("🔄 Regenerating quiz with new question count..."):
                quiz_questions, error = assistant.generate_quiz(
                    st.session_state.current_text, 
                    st.session_state.num_quiz_questions
                )
                if not error:
                    st.session_state.quiz_questions = quiz_questions
                    st.session_state.last_num_quiz_questions = st.session_state.num_quiz_questions
                    reset_quiz_state()
        
        elif st.session_state.show_flashcards:
            with st.spinner("🔄 Updating flashcards with new count..."):
                flashcards, error = assistant.create_flashcards(
                    st.session_state.current_text, 
                    st.session_state.num_flashcards
                )
                if not error:
                    st.session_state.flashcards = flashcards
                    st.session_state.last_num_flashcards = st.session_state.num_flashcards
        
        st.session_state.settings_changed = False
        
    except Exception as e:
        st.error(f"Error regenerating content: {str(e)}")

def display_quiz_interface():
    """Display the quiz interface with proper state management"""
    st.markdown("### ❓ Fill-in-the-Blank Quiz")
    st.markdown("**Try to fill in the missing words! Type your answers and click 'Submit All Answers' when done.**")
    
    # Initialize answers in session state if not present
    for i in range(len(st.session_state.quiz_questions)):
        if f'user_answer_{i}' not in st.session_state:
            st.session_state[f'user_answer_{i}'] = ""
    
    # Display all questions first
    for i, qa in enumerate(st.session_state.quiz_questions):
        st.markdown(f"**Q{i+1}:** {qa['question']}")
        
        # Use a unique key for each text input
        user_answer = st.text_input(
            f"Your answer for Q{i+1}:", 
            value=st.session_state[f'user_answer_{i}'],
            key=f"quiz_answer_{i}",
            placeholder="Type your answer here..."
        )
        
        # Store the answer in session state
        st.session_state[f'user_answer_{i}'] = user_answer
        
        # Show correct answer if already submitted
        if st.session_state.quiz_submitted:
            if user_answer.lower().strip() == qa['answer'].lower():
                st.markdown(f'<div class="correct-answer">✅ Correct! Your answer: "{user_answer}"</div>', unsafe_allow_html=True)
            else:
                st.markdown(f'<div class="incorrect-answer">❌ The correct answer is: "{qa["answer"]}"</div>', unsafe_allow_html=True)
        
        st.markdown("---")
    
    # Submit button
    col1, col2, col3 = st.columns([1, 1, 2])
    with col1:
        if st.button("Submit All Answers", type="primary"):
            st.session_state.quiz_submitted = True
            st.rerun()
    with col2:
        if st.button("Reset Quiz"):
            reset_quiz_state()
            st.rerun()
    with col3:
        if st.session_state.settings_changed:
            st.markdown('<div class="setting-changed">⚠️ Settings changed - quiz needs regeneration</div>', unsafe_allow_html=True)

def reset_quiz_state():
    """Reset all quiz-related session state"""
    st.session_state.quiz_submitted = False
    for key in list(st.session_state.keys()):
        if key.startswith('user_answer_'):
            st.session_state[key] = ""

def clear_all_content():
    """Clear all generated content"""
    st.session_state.show_quiz = False
    st.session_state.show_summary = False
    st.session_state.show_flashcards = False
    st.session_state.generated_summary = None
    st.session_state.quiz_questions = []
    st.session_state.flashcards = []
    st.session_state.quiz_submitted = False
    st.session_state.settings_changed = False
    reset_quiz_state()

def main():
    # Initialize session state
    initialize_session_state()
    
    # Initialize the AI Study Assistant
    assistant = AIStudyAssistant()
    
    # Header
    st.markdown('<h1 class="main-header">🤖 AI Study Assistant</h1>', unsafe_allow_html=True)
    st.markdown("### Transform any text into study materials!")
    
    # Sidebar with settings
    with st.sidebar:
        st.header("📊 Settings")
        st.markdown("---")
        
        # Summary settings
        st.subheader("📄 Summary Settings")
        new_summary_ratio = st.slider(
            "Summary Length Ratio", 
            0.1, 0.5, st.session_state.summary_ratio, 0.05,
            help="Higher ratio = longer summary",
            key="summary_ratio_slider"
        )
        
        # Quiz settings
        st.subheader("❓ Quiz Settings")
        new_num_quiz_questions = st.slider(
            "Number of Quiz Questions", 
            3, 10, st.session_state.num_quiz_questions,
            help="Number of fill-in-the-blank questions to generate",
            key="quiz_questions_slider"
        )
        
        # Flashcard settings
        st.subheader("🎴 Flashcard Settings")
        new_num_flashcards = st.slider(
            "Number of Flashcards", 
            5, 20, st.session_state.num_flashcards,
            help="Number of vocabulary flashcards to generate",
            key="flashcards_slider"
        )
        
        # Update session state with new values
        st.session_state.summary_ratio = new_summary_ratio
        st.session_state.num_quiz_questions = new_num_quiz_questions
        st.session_state.num_flashcards = new_num_flashcards
        
        # Check for settings changes
        handle_settings_change()
        
        # Regenerate button if settings changed
        if st.session_state.settings_changed:
            st.markdown("---")
            if st.button("🔄 Apply New Settings", type="primary", use_container_width=True):
                regenerate_content(assistant)
                st.rerun()
        
        st.markdown("---")
        st.markdown("### 💡 How to use:")
        st.markdown("""
        1. Paste your text below
        2. Click your desired action button
        3. Adjust settings in sidebar
        4. Click 'Apply New Settings' if needed
        5. Get updated study materials!
        """)
        
        # Clear all button
        if st.button("🗑️ Clear All", use_container_width=True):
            clear_all_content()
            st.rerun()
    
    # Main content area
    col1, col2 = st.columns([2, 1])
    
    with col1:
        # Text input area
        st.markdown("### 📝 Input Text")
        input_text = st.text_area(
            "Paste your study text here:",
            height=200,
            placeholder="Paste your textbook chapter, article, or any study material here...",
            help="The longer and more detailed the text, the better the results!",
            key="text_input"
        )
        
        # Update current text if input changes
        if input_text != st.session_state.current_text:
            st.session_state.current_text = input_text
            # Clear generated content when text changes
            if input_text.strip() != st.session_state.current_text.strip():
                clear_all_content()
        
        # Word count display
        if input_text:
            word_count = len(input_text.split())
            st.markdown(f'<div class="word-count">📊 Word Count: {word_count}</div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown("### 🎯 Actions")
        st.markdown("Choose what you want to generate:")
        
        # Action buttons
        col1, col2, col3 = st.columns(3)
        
        with col1:
            if st.button("📄 Summarize", use_container_width=True):
                if input_text.strip():
                    clear_all_content()
                    st.session_state.show_summary = True
                    st.session_state.current_text = input_text
                else:
                    st.warning("Please enter some text first!")
                    
        with col2:
            if st.button("❓ Generate Quiz", use_container_width=True):
                if input_text.strip():
                    clear_all_content()
                    st.session_state.show_quiz = True
                    st.session_state.current_text = input_text
                else:
                    st.warning("Please enter some text first!")
                    
        with col3:
            if st.button("🎴 Create Flashcards", use_container_width=True):
                if input_text.strip():
                    clear_all_content()
                    st.session_state.show_flashcards = True
                    st.session_state.current_text = input_text
                else:
                    st.warning("Please enter some text first!")
    
    # Process and display results
    if st.session_state.current_text.strip():
        # Show settings changed warning
        if st.session_state.settings_changed:
            st.warning("⚠️ You've changed the settings! Click 'Apply New Settings' in the sidebar to update the content.")
        
        # Generate content on first click or when settings applied
        if (st.session_state.show_summary and st.session_state.generated_summary is None) or \
           (st.session_state.show_quiz and not st.session_state.quiz_questions) or \
           (st.session_state.show_flashcards and not st.session_state.flashcards):
            
            if st.session_state.show_summary:
                with st.spinner("🤖 Generating summary..."):
                    summary = assistant.summarize_text(
                        st.session_state.current_text, 
                        st.session_state.summary_ratio
                    )
                    st.session_state.generated_summary = summary
                    st.session_state.last_summary_ratio = st.session_state.summary_ratio
            
            elif st.session_state.show_quiz:
                with st.spinner("🤖 Creating quiz questions..."):
                    quiz_questions, error = assistant.generate_quiz(
                        st.session_state.current_text, 
                        st.session_state.num_quiz_questions
                    )
                    if error:
                        st.error(error)
                    else:
                        st.session_state.quiz_questions = quiz_questions
                        st.session_state.last_num_quiz_questions = st.session_state.num_quiz_questions
            
            elif st.session_state.show_flashcards:
                with st.spinner("🤖 Creating flashcards..."):
                    flashcards, error = assistant.create_flashcards(
                        st.session_state.current_text, 
                        st.session_state.num_flashcards
                    )
                    if error:
                        st.error(error)
                    else:
                        st.session_state.flashcards = flashcards
                        st.session_state.last_num_flashcards = st.session_state.num_flashcards
        
        # Display generated content
        if st.session_state.show_summary and st.session_state.generated_summary:
            st.markdown("### 📄 Summary")
            st.markdown('<div class="summary-box">', unsafe_allow_html=True)
            st.write(st.session_state.generated_summary)
            st.markdown('</div>', unsafe_allow_html=True)
            
            # Summary statistics
            orig_words = len(st.session_state.current_text.split())
            summary_words = len(st.session_state.generated_summary.split())
            if orig_words > 0:
                compression = ((orig_words - summary_words) / orig_words) * 100
                st.caption(f"Compression: {compression:.1f}% ({orig_words} → {summary_words} words) | Ratio: {st.session_state.summary_ratio}")
        
        elif st.session_state.show_quiz and st.session_state.quiz_questions:
            display_quiz_interface()
        
        elif st.session_state.show_flashcards and st.session_state.flashcards:
            st.markdown("### 🎴 Vocabulary Flashcards")
            st.markdown(f"**Showing {len(st.session_state.flashcards)} flashcards - Click to expand!**")
            
            # Display flashcards in a grid
            cols = st.columns(2)
            for i, card in enumerate(st.session_state.flashcards):
                with cols[i % 2]:
                    with st.expander(f"**{card['word']}**", expanded=False):
                        st.markdown(f"*Example:* {card['sentence']}")
    
    else:
        # Demo section when no text is provided
        if not any([st.session_state.show_quiz, st.session_state.show_summary, st.session_state.show_flashcards]):
            st.markdown("---")
            st.markdown("### 🚀 Quick Start")
            
            # Sample text for demo
            sample_text = """
            Artificial intelligence (AI) is intelligence demonstrated by machines, as opposed to natural intelligence displayed by animals including humans. Leading AI textbooks define the field as the study of intelligent agents: any system that perceives its environment and takes actions that maximize its chance of achieving its goals. AI applications include advanced web search engines, recommendation systems, understanding human speech, self-driving cars, automated decision-making, and competing at the highest level in strategic game systems.

            Machine learning is a subset of AI that often uses statistical techniques to give computers the ability to learn with data, without being explicitly programmed. The term is sometimes used broadly to describe any functionality that has been learned from data, including rules-based systems and pattern recognition. Deep learning is a subset of machine learning that uses multiple layers to progressively extract higher-level features from raw input.

            Natural language processing (NLP) is a subfield of linguistics, computer science, and artificial intelligence concerned with the interactions between computers and human language. It focuses on how to program computers to process and analyze large amounts of natural language data. The goal is a computer capable of understanding the contents of documents, including the contextual nuances of the language within them.
            """
            
            with st.expander("🎯 Click here to try with sample text about Artificial Intelligence"):
                if st.button("Use Sample Text"):
                    st.session_state.current_text = sample_text
                    st.rerun()

    # Footer
    st.markdown("---")
    st.markdown(
        "<div style='text-align: center; color: #666;'>"
        "Built with ❤️ using Streamlit | AI Study Assistant v2.0"
        "</div>",
        unsafe_allow_html=True
    )

if __name__ == "__main__":
    main()
