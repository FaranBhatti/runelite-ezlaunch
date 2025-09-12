# RuneLite EZLaunch - Project Roadmap

## Project Overview
A clean, minimal GUI application that streamlines managing multiple Jagex accounts for RuneLite development through an intuitive three-screen interface.

## Core Problem
When using Jagex Accounts with RuneLite, developers must manually:
1. Configure RuneLite with `--insecure-write-credentials`
2. Launch via Jagex launcher to generate credentials
3. Copy credentials to development environment
4. Repeat for each account

## Solution
Create a modern, minimal GUI with three dedicated screens:
1. **Main Menu** - Clean landing page with navigation
2. **Account Launcher** - View and launch configured accounts
3. **Account Manager** - Add, remove, and manage account credentials

## Design Philosophy (2025)
Following modern GUI design principles:
- **Minimal & Clean**: Simple interfaces with ample white space
- **Visual Hierarchy**: Clear typography and strategic element placement
- **RuneLite Theme**: Authentic RuneLite colors and dark theme aesthetic
- **User-Centric**: Intuitive navigation with immediate feedback
- **Fixed Layout**: Compact, non-resizable window optimized for purpose

## Application Architecture

### Screen 1: Main Menu
- **Purpose**: Clean landing page and navigation hub  
- **Design**: Minimal layout with app title and two primary buttons
- **Features**:
  - Application branding (RuneLite EZLaunch title)
  - Navigate to Account Launcher
  - Navigate to Account Manager
  - Developer attribution at bottom

### Screen 2: Account Launcher
- **Purpose**: View configured accounts and launch RuneLite
- **Design**: Account grid/list with launch controls
- **Features**:
  - Display all configured accounts
  - Account status indicators (valid/invalid credentials)
  - One-click RuneLite launching per account
  - Last used timestamps
  - Quick account switching

### Screen 3: Account Manager
- **Purpose**: Add, remove, and manage account credentials
- **Design**: CRUD interface for account management
- **Features**:
  - Add new accounts with guided setup
  - Remove existing accounts safely
  - Edit account display names
  - Credential validation and testing
  - Secure credential storage with encryption

## Technical Architecture

### Frontend Framework
- **Python + Tkinter**: Cross-platform GUI framework
- **Modern Styling**: Custom themes with 2025 design principles
- **Responsive Layout**: Adaptive grid system for different screen sizes
- **Component-Based**: Reusable UI components for consistency

### Navigation System
- **Screen Manager**: Handle transitions between three main screens
- **State Management**: Maintain application state across screens
- **Route Management**: Clean navigation with breadcrumbs

### Backend Systems
- **Credential Manager**: Secure storage and retrieval of account data
- **Encryption Service**: AES-256 encryption for sensitive data
- **File Manager**: Safe file operations for credential storage
- **RuneLite Launcher**: Cross-platform launcher integration

### Data Storage
- **Encrypted Credentials**: AES-256 encrypted account credentials
- **Application Config**: User preferences and settings
- **Account Metadata**: Display names, last used, status indicators
- **Secure Key Management**: Master password or system keychain integration

### Security Features
- **Data Encryption**: All credential data encrypted at rest
- **Memory Protection**: Secure handling of credentials in memory
- **Auto-Lock**: Automatic timeout for security
- **Safe Cleanup**: Secure deletion of credential files

## Development Phases

### Phase 1: Core Architecture & Main Menu ✅ COMPLETED
- [x] Set up new clean architecture
- [x] Create screen management system
- [x] Design minimal main menu interface
- [x] Implement navigation framework
- [x] Apply RuneLite theme styling system

### Phase 2: Account Management System ✅ COMPLETED
- [x] Build account storage with encryption
- [x] Design guided account setup wizard
- [x] Create account CRUD operations (add/remove/edit)
- [x] Implement secure credential handling with Fernet encryption
- [x] Add account display interface with status indicators
- [x] Build account manager screen with treeview interface
- [x] Implement persistent encrypted storage in RuneLite directory

### Phase 3: Account Launcher System 🚧 IN PROGRESS
- [x] Build account display interface
- [x] Create launch button UI components
- [x] Add account status indicators
- [ ] Implement RuneLite process launching
- [ ] Add credential injection system
- [ ] Implement launch monitoring and error handling

### Phase 4: Advanced Features & Polish
- [ ] Enhanced launch configurations
- [ ] Launch history and tracking
- [ ] Advanced security features
- [ ] Cross-platform testing and optimization
- [ ] UI/UX refinements and performance improvements

### Phase 5: Testing & Documentation
- [ ] Comprehensive testing across platforms
- [ ] Security audit and validation
- [ ] User documentation and guides
- [ ] Developer documentation
- [ ] Release preparation

## Git Flow Strategy

### Branch Structure
- `main` - Production ready code
- `develop` - Integration branch for features
- `feature/*` - Individual feature development
- `hotfix/*` - Critical bug fixes

### Feature Branches
- `feature/main-menu` ✅ - Clean main menu interface (COMPLETED)
- `feature/manage-accounts-ui` ✅ - Account CRUD operations and encryption (COMPLETED) 
- `feature/launch-accounts` 🚧 - RuneLite launching functionality (IN PROGRESS)
- `feature/advanced-features` - Enhanced features and optimizations (PLANNED)
- `feature/testing-documentation` - Testing and documentation (PLANNED)

## Target User Workflow

### Initial Setup
1. User opens RuneLite EZLaunch (Main Menu)
2. Clicks "Manage Accounts" → Account Manager screen
3. Clicks "Add Account" → Guided setup wizard
4. Follows credential extraction process
5. Returns to Main Menu

### Daily Usage
1. User opens RuneLite EZLaunch (Main Menu)
2. Clicks "Launch Accounts" → Account Launcher screen
3. Selects desired account from grid/list
4. Clicks "Launch" button
5. RuneLite opens with selected account credentials

### Account Management
1. Navigate to Account Manager screen
2. Add new accounts via guided wizard
3. Remove unused accounts safely
4. Edit account display names
5. Validate credential status

## Future Feature Ideas

### Online Status Monitoring
- **Purpose**: Monitor the online status of each configured account
- **Implementation**: Integration with RuneScape/OSRS APIs or game client monitoring
- **Features**:
  - Real-time online/offline status indicators
  - Last seen timestamps
  - Account activity monitoring
  - Visual status indicators in Account Launcher screen
- **Priority**: Low (future enhancement after core functionality complete)

## Success Criteria
- Reduces account switching time from minutes to seconds
- Eliminates manual credential file management
- Provides secure, reliable credential storage
- Works consistently across different platforms
- Intuitive interface requiring minimal learning curve