# Study Assistant AI - Setup Guide

## Quick Start

### 1. Install Ollama
- Visit [https://ollama.ai](https://ollama.ai)
- Download and install Ollama for your operating system
- Start Ollama service: `ollama serve`

### 2. Install a Model
```bash
# Choose one or more models:
ollama pull llama2        # General purpose (7B parameters)
ollama pull mistral       # Fast and efficient (7B parameters)
ollama pull codellama     # Great for programming (7B parameters)
ollama pull phi3          # Microsoft's efficient model (3.8B parameters)
```

### 3. Install Python Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the Application
```bash
# Option 1: Use the launcher (recommended)
python launch.py

# Option 2: Run CLI directly
python study_assistant.py

# Option 3: Run GUI directly
python study_assistant_gui.py
```

## System Requirements

### Minimum Requirements
- **RAM**: 8GB (for 7B models)
- **Storage**: 4GB free space
- **CPU**: Modern multi-core processor
- **OS**: Windows 10+, macOS 10.15+, or Linux

### Recommended Requirements
- **RAM**: 16GB+ (for larger models)
- **Storage**: 10GB+ free space
- **GPU**: NVIDIA GPU with 8GB+ VRAM (for faster inference)
- **CPU**: Modern 8-core processor

## Model Recommendations

### For General Study
- **llama2**: Best overall performance, good for all subjects
- **mistral**: Fast and efficient, good for quick answers

### For Programming
- **codellama**: Specialized for code generation and explanation
- **phi3**: Good balance of performance and speed

### For Limited Resources
- **phi3**: Smallest model, works on 8GB RAM
- **llama2:7b**: Standard size, good performance

## Troubleshooting

### Common Issues

1. **"Connection refused" error**
   - Ensure Ollama is running: `ollama serve`
   - Check if port 11434 is available
   - Restart Ollama service

2. **"Model not found" error**
   - List available models: `ollama list`
   - Install a model: `ollama pull llama2`
   - Check model name in config.json

3. **Out of memory errors**
   - Use a smaller model like `phi3`
   - Close other applications
   - Reduce context length in config

4. **Slow responses**
   - Use a smaller model
   - Ensure adequate RAM
   - Consider using GPU acceleration

### Performance Tips

1. **Use appropriate model size**
   - 7B models: Good balance of quality and speed
   - 13B+ models: Better quality but slower
   - 3B models: Fast but lower quality

2. **Optimize context length**
   - Reduce max_context_length in config.json
   - Clear conversation with `/new` command
   - Restart application periodically

3. **GPU acceleration**
   - Install CUDA for NVIDIA GPUs
   - Ollama will automatically use GPU if available
   - Check GPU usage with `nvidia-smi`

## Advanced Configuration

### Custom Model Settings
Edit `config.json` to customize behavior:

```json
{
  "default_model": "llama2",
  "max_context_length": 20,
  "response_formatting": true,
  "auto_save": true,
  "log_level": "INFO"
}
```

### Environment Variables
Set these for custom behavior:

```bash
export OLLAMA_HOST=localhost:11434
export OLLAMA_MODEL=llama2
```

### Batch Processing
Process multiple questions from a file:

```python
from study_assistant import StudyAssistant

assistant = StudyAssistant()

with open('questions.txt', 'r') as f:
    for question in f:
        response = assistant.process_query(question.strip())
        print(f"Q: {question}")
        print(f"A: {response}\n")
```

## Getting Help

1. **Check logs**: Look at `study_assistant.log` for errors
2. **Test connection**: Run `ollama list` to verify Ollama is working
3. **Simple test**: Ask a basic question first
4. **Restart services**: Restart both Ollama and the application

## Next Steps

1. **Explore features**: Try different commands and features
2. **Customize**: Modify config.json for your preferences
3. **Add models**: Install additional models for different use cases
4. **Integrate**: Use the API for custom applications

Happy studying! 🎓
