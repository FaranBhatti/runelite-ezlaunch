# RuneLite EZLaunch

A clean, minimal GUI application that streamlines managing multiple Jagex accounts for RuneLite development through an intuitive three-screen interface.

## Overview

RuneLite EZLaunch automates the tedious process of managing multiple RuneLite accounts by providing a centralized interface for credential management and one-click launching. Built with modern 2025 design principles and authentic RuneLite theming.

## Features

### ✅ Phase 1 Complete: Core Architecture
- **Modern GUI Interface**: Clean three-screen design with RuneLite theme
- **Component-Based Architecture**: Scalable, maintainable codebase
- **Professional Navigation**: Intuitive screen management system
- **Authentic Styling**: RuneLite color palette and dark theme

### 🚧 Coming Soon
- **Account Management**: Add, remove, and configure multiple accounts
- **Credential Security**: AES-256 encryption for secure storage
- **One-Click Launching**: Direct RuneLite integration
- **Cross-Platform Support**: Windows, macOS, and Linux compatibility

## Installation

### Prerequisites
- Python 3.8 or higher
- tkinter (usually included with Python)

### Setup
```bash
git clone https://github.com/FaranBhatti/runelite-ezlaunch.git
cd runelite-ezlaunch
python3 main.py
```

## Usage

1. **Main Menu**: Choose between launching accounts or managing them
2. **Launch Accounts**: View and launch configured accounts (Phase 2)
3. **Manage Accounts**: Add, remove, and configure account credentials (Phase 3)

## Architecture

### Directory Structure
```
runelite-ezlaunch/
├── main.py                          # Clean entry point
├── src/
│   ├── app.py                       # Main application coordination
│   ├── managers/
│   │   └── screen_manager.py        # Navigation logic
│   ├── screens/
│   │   ├── base_screen.py           # Shared screen functionality
│   │   ├── main_menu.py             # Main menu screen
│   │   ├── account_launcher.py      # Account launcher screen
│   │   └── account_manager.py       # Account manager screen
│   ├── styles/
│   │   ├── colors.py                # RuneLite color constants
│   │   └── theme.py                 # Theme configuration
│   └── config/
│       └── constants.py             # Application configuration
├── ROADMAP.md                       # Detailed development plan
└── .gitignore                       # Git ignore rules
```

### Design Philosophy
- **Minimal & Clean**: Simple interfaces with ample white space
- **Visual Hierarchy**: Clear typography and strategic element placement
- **RuneLite Theme**: Authentic RuneLite colors and dark theme aesthetic
- **User-Centric**: Intuitive navigation with immediate feedback
- **Fixed Layout**: Compact, non-resizable window optimized for purpose

## Development

### Git Flow
We follow [Atlassian Git Flow](https://www.atlassian.com/git/tutorials/comparing-workflows/gitflow-workflow) practices:

- **`main`**: Production ready releases only
- **`develop`**: Integration branch for features
- **`feature/*`**: Individual feature development
- **`hotfix/*`**: Critical bug fixes

### Development Setup
```bash
# Clone and setup
git clone https://github.com/FaranBhatti/runelite-ezlaunch.git
cd runelite-ezlaunch
git checkout develop

# Create feature branch
git checkout -b feature/your-feature-name

# After development
git checkout develop
git merge feature/your-feature-name
git branch -d feature/your-feature-name
```

### Running Tests
```bash
python3 main.py  # Manual testing of GUI
```

## Contributing

1. Fork the repository
2. Create a feature branch from `develop`
3. Make your changes following the existing architecture
4. Test thoroughly
5. Submit a pull request to `develop` branch

## Roadmap

### Current Phase: Phase 1 ✅ COMPLETED
- [x] Component-based architecture
- [x] Screen management system
- [x] RuneLite theme styling
- [x] Three-screen navigation

### Next: Phase 2 - Account Launcher Screen
- [ ] Account display interface
- [ ] Launch button functionality  
- [ ] Account status indicators
- [ ] Last used tracking

### Future Phases
- **Phase 3**: Account Manager Screen
- **Phase 4**: Encryption & Security
- **Phase 5**: RuneLite Integration
- **Phase 6**: Polish & Testing

See [ROADMAP.md](ROADMAP.md) for detailed development plan.

## The Problem We Solve

When using Jagex Accounts with RuneLite, developers must manually:
1. Configure RuneLite with `--insecure-write-credentials`
2. Launch via Jagex launcher to generate credentials
3. Copy credentials to development environment
4. Repeat for each account

**RuneLite EZLaunch automates this entire workflow.**

## Future Features

### Online Status Monitoring
- Real-time online/offline status indicators
- Last seen timestamps
- Account activity monitoring
- Integration with RuneScape APIs

## Technical Details

- **Framework**: Python + tkinter
- **Architecture**: Component-based with separation of concerns
- **Styling**: Custom ttk styling with RuneLite color palette
- **Security**: Planned AES-256 encryption for credentials
- **Cross-Platform**: Designed for Windows, macOS, and Linux

## License

This project is developed for the RuneLite community to improve the development workflow.

## Credits

Developed by **wiz**

Built for the RuneLite development community to streamline account management workflows.

---

**Note**: This application is currently in Phase 1 development. Core functionality is complete, with account management and RuneLite integration coming in future phases.