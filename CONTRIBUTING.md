# Contributing to Family Guy Reel Generator

Thank you for your interest in contributing to the Family Guy Reel Generator! This document provides guidelines for contributing to the project.

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- Git
- ElevenLabs API account (for testing voice features)

### Development Setup

1. **Fork and clone the repository**
   ```bash
   git clone https://github.com/YOUR_USERNAME/familyguyreelgenerator.git
   cd familyguyreelgenerator
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   ```bash
   cp .env.example .env
   # Edit .env with your API keys
   ```

## 🐛 Reporting Bugs

Before creating bug reports, please check existing issues to avoid duplicates.

### Bug Report Template

When creating a bug report, include:

- **Description**: Clear description of the bug
- **Steps to Reproduce**: Detailed steps to reproduce the issue
- **Expected Behavior**: What you expected to happen
- **Actual Behavior**: What actually happened
- **Environment**: 
  - OS (Windows/macOS/Linux)
  - Python version
  - Package versions
- **Logs**: Relevant error messages or logs
- **Additional Context**: Screenshots, videos, or additional information

## ✨ Suggesting Enhancements

Enhancement suggestions are welcome! Please include:

- **Feature Description**: Clear description of the proposed feature
- **Use Case**: Why this feature would be useful
- **Implementation Ideas**: If you have ideas on how to implement it
- **Alternative Solutions**: Any alternative solutions you've considered

## 🔧 Code Contributions

### Code Style

- Follow PEP 8 guidelines
- Use meaningful variable and function names
- Add comments for complex logic
- Include docstrings for functions and classes

### Pull Request Process

1. **Create a feature branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. **Make your changes**
   - Write clean, well-documented code
   - Add comments where necessary
   - Follow existing code patterns

3. **Test your changes**
   - Ensure your code works with different script formats
   - Test with and without optional files (images, background video)
   - Verify no existing functionality is broken

4. **Commit your changes**
   ```bash
   git add .
   git commit -m "feat: add your feature description"
   ```

   Use conventional commit messages:
   - `feat:` for new features
   - `fix:` for bug fixes
   - `docs:` for documentation changes
   - `refactor:` for code refactoring
   - `test:` for adding tests

5. **Push and create pull request**
   ```bash
   git push origin feature/your-feature-name
   ```

### Pull Request Guidelines

- **Title**: Clear, descriptive title
- **Description**: Detailed description of changes
- **Linked Issues**: Reference any related issues
- **Testing**: Describe how you tested the changes
- **Screenshots**: Include screenshots for UI changes

## 🧪 Testing

### Manual Testing

Before submitting:

1. Test with different script formats
2. Test error handling (missing API keys, network issues)
3. Test with different file configurations
4. Verify output video quality and synchronization

### Test Cases to Consider

- Empty script file
- Script with only one character
- Script with special characters
- Missing character images
- Missing background video
- Invalid API keys
- Network connectivity issues

## 📝 Documentation

### Code Documentation

- Add docstrings to all functions and classes
- Include parameter descriptions and return values
- Add inline comments for complex logic

### README Updates

If your changes affect usage:
- Update installation instructions if needed
- Add new configuration options
- Update examples
- Document new features

## 🎨 Areas for Contribution

### High Priority

- **Error Handling**: Improve error messages and recovery
- **Performance**: Optimize video processing and API calls
- **Testing**: Add automated tests
- **Documentation**: Improve code documentation

### Medium Priority

- **Features**: New characters, voice options, video effects
- **UI/UX**: Better script format, progress indicators
- **Configuration**: More customization options
- **Examples**: More script examples and templates

### Low Priority

- **Refactoring**: Code organization improvements
- **Optimization**: Memory usage, processing speed
- **Compatibility**: Support for different platforms

## 🔒 Security

### Reporting Security Issues

Please do not create public issues for security vulnerabilities. Instead:

1. Email the maintainers directly
2. Provide detailed information about the vulnerability
3. Allow time for the issue to be addressed before disclosure

### Security Best Practices

- Never commit API keys or sensitive information
- Validate all user inputs
- Use secure API calls
- Handle file operations safely

## 📞 Getting Help

### Communication Channels

- **GitHub Issues**: Bug reports, feature requests
- **GitHub Discussions**: General questions, ideas
- **Email**: Security issues, private matters

### Response Times

- Bug fixes: Within 1-2 weeks
- Feature requests: Within 2-4 weeks
- Security issues: Within 24-48 hours

## 🏆 Recognition

Contributors will be:
- Listed in the project's contributor section
- Mentioned in release notes for significant contributions
- Credited in documentation for major features

## 📋 Code of Conduct

### Our Standards

- Be respectful and inclusive
- Focus on constructive feedback
- Help others learn and grow
- Maintain professionalism

### Unacceptable Behavior

- Harassment or discrimination
- Offensive language or content
- Spam or irrelevant content
- Violation of privacy

### Enforcement

Violations may result in:
- Warning
- Temporary ban
- Permanent ban

Report issues to project maintainers.

## 📄 License

By contributing to Family Guy Reel Generator, you agree that your contributions will be licensed under the MIT License.

---

Thank you for contributing to Family Guy Reel Generator! 🎉
