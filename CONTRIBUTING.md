# Contributing to BBMill

Thank you for your interest in contributing to BBMill! This document provides guidelines and instructions for contributing to the project.

## 🤝 Code of Conduct

We are committed to providing a welcoming and inclusive environment. Please be respectful and constructive in all interactions.

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- GTK 4.0 and libadwaita
- ADB and Fastboot tools
- Git

### Setting Up Development Environment

1. **Fork and clone the repository**
```bash
git clone https://github.com/yourusername/BBMill.git
cd BBMill
```

2. **Install system dependencies**

Ubuntu/Debian:
```bash
sudo apt-get update
sudo apt-get install python3 python3-pip python3-gi python3-gi-cairo \
                     gir1.2-gtk-4.0 gir1.2-adw-1 libgirepository1.0-dev \
                     gcc libcairo2-dev pkg-config python3-dev \
                     adb fastboot usbutils
```

Fedora:
```bash
sudo dnf install python3 python3-pip python3-gobject gtk4 libadwaita \
                 cairo-gobject-devel android-tools usbutils
```

Arch Linux:
```bash
sudo pacman -S python python-pip python-gobject gtk4 libadwaita \
               cairo android-tools usbutils
```

3. **Install Python dependencies**
```bash
pip3 install -r requirements.txt
```

4. **Run the application**
```bash
python3 src/main.py
```

## 📝 Development Guidelines

### Code Style

- Follow PEP 8 style guide
- Use type hints where appropriate
- Write docstrings for all functions and classes
- Keep functions focused and concise

### Code Formatting

We use `black` for code formatting:
```bash
black src/
```

### Linting

Run flake8 to check for issues:
```bash
flake8 src/
```

### Type Checking

Use mypy for type checking:
```bash
mypy src/
```

## 🧪 Testing

### Running Tests

```bash
pytest tests/
```

### Writing Tests

- Write tests for all new features
- Maintain test coverage above 80%
- Use descriptive test names
- Test edge cases and error conditions

## 📚 Documentation

### Code Documentation

- Write clear docstrings using Google style
- Document parameters, return values, and exceptions
- Include usage examples for complex functions

### User Documentation

- Update README.md for user-facing changes
- Add guides to docs/ directory
- Include screenshots for UI changes

## 🔧 Project Structure

```
BBMill/
├── src/
│   ├── core/           # Core application logic
│   ├── ui/             # User interface components
│   ├── device/         # Device management
│   ├── plugins/        # Plugin system
│   └── utils/          # Utility functions
├── resources/          # Application resources
├── docs/               # Documentation
├── tests/              # Test suite
└── scripts/            # Build and deployment scripts
```

## 🎯 Areas for Contribution

### High Priority

- [ ] Device driver improvements
- [ ] ROM flashing automation
- [ ] Application repository expansion
- [ ] Documentation improvements
- [ ] Bug fixes

### Medium Priority

- [ ] UI/UX enhancements
- [ ] Performance optimizations
- [ ] Additional device support
- [ ] Plugin development
- [ ] Internationalization

### Low Priority

- [ ] Code refactoring
- [ ] Test coverage improvements
- [ ] Build system enhancements

## 📋 Pull Request Process

1. **Create a feature branch**
```bash
git checkout -b feature/your-feature-name
```

2. **Make your changes**
   - Write clean, documented code
   - Add tests for new functionality
   - Update documentation as needed

3. **Commit your changes**
```bash
git add .
git commit -m "feat: add your feature description"
```

Use conventional commit messages:
- `feat:` New feature
- `fix:` Bug fix
- `docs:` Documentation changes
- `style:` Code style changes
- `refactor:` Code refactoring
- `test:` Test additions or changes
- `chore:` Build process or auxiliary tool changes

4. **Push to your fork**
```bash
git push origin feature/your-feature-name
```

5. **Create a Pull Request**
   - Provide a clear description of changes
   - Reference any related issues
   - Include screenshots for UI changes
   - Ensure all tests pass

## 🐛 Reporting Bugs

### Before Reporting

- Check if the bug has already been reported
- Verify you're using the latest version
- Test with a clean configuration

### Bug Report Template

```markdown
**Describe the bug**
A clear description of what the bug is.

**To Reproduce**
Steps to reproduce the behavior:
1. Go to '...'
2. Click on '...'
3. See error

**Expected behavior**
What you expected to happen.

**Screenshots**
If applicable, add screenshots.

**Environment:**
- OS: [e.g., Ubuntu 22.04]
- Python version: [e.g., 3.10]
- BBMill version: [e.g., 0.1.0]
- Device: [e.g., BlackBerry Z30 STA100-1]

**Additional context**
Any other relevant information.
```

## 💡 Feature Requests

We welcome feature requests! Please:

1. Check if the feature has already been requested
2. Provide a clear use case
3. Explain the expected behavior
4. Consider implementation complexity

## 📞 Getting Help

- **GitHub Discussions**: For questions and discussions
- **GitHub Issues**: For bug reports and feature requests
- **Discord**: Join our community server

## 🏆 Recognition

Contributors will be recognized in:
- README.md contributors section
- Release notes
- Project documentation

## 📄 License

By contributing, you agree that your contributions will be licensed under the MIT License.

---

Thank you for contributing to BBMill! Together, we're building something amazing for the BlackBerry community. 🚀