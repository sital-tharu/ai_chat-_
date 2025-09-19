# Study Assistant AI

A locally-hosted AI tutoring application that uses the Ollama LLM API to provide intelligent tutoring and learning support. This application serves as a personal study companion that can answer questions, explain concepts, and help manage study activities without requiring internet connectivity or external API keys.

## Features

### Core Features
- **Interactive Query System**: Ask questions on any subject and get detailed explanations
- **Ollama Integration**: Uses local Ollama models for privacy and offline functionality
- **Conversation Context**: Maintains conversation history for follow-up questions
- **Response Enhancement**: Well-formatted responses with examples and analogies
- **Study Management**: Create and save study notes, track topics, and generate session summaries

### Advanced Features
- **Multi-Model Support**: Switch between different Ollama models
- **Session Statistics**: Track study time, topics covered, and questions asked
- **Note Taking**: Save important concepts and insights
- **Topic Tracking**: Automatically identify and track study subjects
- **Error Handling**: Robust error handling with graceful fallbacks

## Prerequisites

1. **Python 3.8+** installed on your system
2. **Ollama** installed and running locally
3. At least one language model installed in Ollama

## Installation

### 1. Install Ollama

Visit [https://ollama.ai](https://ollama.ai) and download Ollama for your operating system.

### 2. Install a Language Model

After installing Ollama, pull a model:

```bash
# Recommended models (choose one or more)
ollama pull llama2        # General purpose, good for most subjects
ollama pull mistral       # Fast and efficient
ollama pull codellama     # Great for programming questions
ollama pull phi3          # Microsoft's efficient model
```

### 3. Install Python Dependencies

```bash
pip install -r requirements.txt
```

## Usage

### Basic Usage

1. **Start the application**:
   ```bash
   python study_assistant.py
   ```

2. **Ask questions**:
   ```
   > What is photosynthesis?
   > Can you explain calculus derivatives?
   > How do I write a Python function?
   ```

3. **Use commands**:
   ```
   > /help          # Show all commands
   > /new           # Start new conversation
   > /save          # Save current session
   > /notes         # View saved notes
   > /stats         # Show session statistics
   > /note <text>   # Add a study note
   > /model <name>  # Switch models
   > quit           # Exit application
   ```

### Example Session

```
🎓 Welcome to Study Assistant AI!
Type 'help' for commands, 'quit' to exit.

> What is machine learning?

🤖 Study Assistant Response:
==================================================

Machine learning is a subset of artificial intelligence (AI) that focuses on the development of algorithms and statistical models that enable computer systems to improve their performance on a specific task through experience, without being explicitly programmed for every scenario.

Key concepts:
- **Training Data**: Large datasets used to teach the model
- **Algorithms**: Mathematical models that learn patterns
- **Prediction**: Making decisions or predictions on new data
- **Supervised Learning**: Learning with labeled examples
- **Unsupervised Learning**: Finding patterns in unlabeled data

Example: Email spam detection learns from thousands of emails to identify spam patterns.

==================================================
💡 Tip: Ask follow-up questions or use '/help' for more commands

> Can you give me a simple example?

🤖 Study Assistant Response:
==================================================

Sure! Here's a simple machine learning example:

**Linear Regression for House Prices**

Imagine you want to predict house prices based on size:

1. **Training Data**:
   - House 1: 1000 sq ft → $200,000
   - House 2: 1500 sq ft → $300,000
   - House 3: 2000 sq ft → $400,000

2. **Learning Process**:
   The algorithm finds the pattern: Price = $100 × Size

3. **Prediction**:
   For a 1200 sq ft house: $100 × 1200 = $120,000

The model learned the relationship between size and price from examples!

==================================================
💡 Tip: Ask follow-up questions or use '/help' for more commands

> /note Machine learning learns patterns from data to make predictions

📝 Note added successfully!

> /stats

📚 Study Session Summary
==============================
Duration: 0:05:23
Questions Asked: 2
Topics Studied: machine learning, artificial intelligence
Notes Created: 1
Model Used: llama2
```

## Configuration

The application uses `config.json` for configuration:

```json
{
  "default_model": "llama2",
  "max_context_length": 20,
  "response_formatting": true,
  "auto_save": true,
  "log_level": "INFO",
  "available_models": ["llama2", "mistral", "codellama", "phi3"],
  "study_features": {
    "note_taking": true,
    "topic_tracking": true,
    "session_stats": true,
    "conversation_history": true
  }
}
```

## File Structure

```
study_assistant/
├── study_assistant.py      # Main application
├── requirements.txt        # Python dependencies
├── config.json            # Configuration file
├── README.md              # This file
├── conversation_history.json  # Saved conversations (auto-generated)
├── study_notes.json       # Saved notes (auto-generated)
├── session_summary.json   # Session statistics (auto-generated)
└── study_assistant.log    # Application logs (auto-generated)
```

## Troubleshooting

### Common Issues

1. **"Model not found" error**:
   - Ensure Ollama is running: `ollama serve`
   - Check available models: `ollama list`
   - Install a model: `ollama pull llama2`

2. **"Connection failed" error**:
   - Verify Ollama is installed and running
   - Check if port 11434 is available
   - Restart Ollama service

3. **Slow responses**:
   - Try a smaller model like `phi3`
   - Reduce context length in config
   - Close other applications to free memory

4. **Memory issues**:
   - Use smaller models
   - Clear conversation context with `/new`
   - Restart the application periodically

### Getting Help

- Check the application logs in `study_assistant.log`
- Use `/help` command in the application
- Ensure Ollama is running: `ollama list`
- Verify Python dependencies: `pip list | grep ollama`

## Advanced Usage

### Custom Models

You can use any Ollama-compatible model:

```bash
# Pull a custom model
ollama pull custom-model

# Switch to it in the app
> /model custom-model
```

### Batch Processing

For processing multiple questions, you can modify the code to read from a file:

```python
# Example: Process questions from a file
with open('questions.txt', 'r') as f:
    for question in f:
        response = assistant.process_query(question.strip())
        print(f"Q: {question}")
        print(f"A: {response}\n")
```

### Integration with Other Tools

The application saves data in JSON format, making it easy to integrate with other tools:

```python
import json

# Load conversation history
with open('conversation_history.json', 'r') as f:
    history = json.load(f)

# Process or analyze the data
for exchange in history:
    print(f"User: {exchange['content']}")
```

## Contributing

Feel free to contribute to this project by:

1. Adding new features
2. Improving error handling
3. Enhancing the user interface
4. Adding support for more file formats
5. Optimizing performance

## License

This project is open source and available under the MIT License.

## Support

For issues and questions:

1. Check the troubleshooting section above
2. Review the application logs
3. Ensure all prerequisites are installed
4. Test with a simple question first

Happy studying! 🎓
