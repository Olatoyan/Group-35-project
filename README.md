# Sports Statistics Calculator and Performance Analyzer

A comprehensive Command Line Interface (CLI) application for analyzing sports statistics and player performance data. This application processes game statistics from CSV files, calculates team and individual performance metrics, analyzes win/loss patterns and scoring trends, implements ranking algorithms, performs season comparisons, and generates detailed sports reports with performance insights and prediction recommendations.

## 🏆 Features

### Core Functionality

- **CSV Data Processing**: Load and validate player and game statistics from CSV files
- **Team Performance Analysis**: Calculate comprehensive team statistics including wins, losses, draws, points, and goal differences
- **Player Performance Metrics**: Analyze individual player performance with custom scoring algorithms
- **League Table Generation**: Create ranked league tables with multiple sorting criteria
- **Scoring Trend Analysis**: Analyze scoring patterns, home/away advantages, and statistical trends
- **Performance Predictions**: Generate strategic recommendations and performance predictions
- **Comprehensive Reporting**: Create detailed reports for teams, leagues, and predictions

### Technical Features

- **Object-Oriented Design**: Proper class hierarchies with inheritance and polymorphism
- **Data Validation**: Comprehensive input validation and error handling
- **Modular Architecture**: Well-structured, maintainable code with clear separation of concerns
- **Logging System**: Comprehensive logging for debugging and monitoring
- **Unit Testing**: Extensive test coverage for all critical functions
- **Error Recovery**: Robust error handling with graceful degradation

## 📋 Requirements

### System Requirements

- Python 3.8 or higher
- Standard library modules only (no external dependencies)
- Operating System: Windows, macOS, or Linux

### Python Standard Library Modules Used

1. **csv** - CSV file processing and data loading
2. **json** - Data serialization and configuration
3. **statistics** - Statistical calculations and analysis
4. **datetime** - Date and time handling
5. **argparse** - Command-line argument parsing
6. **sys** - System-specific parameters and functions
7. **os** - Operating system interface
8. **typing** - Type hints and annotations
9. **dataclasses** - Data structure definitions
10. **collections** - Specialized container datatypes
11. **math** - Mathematical functions
12. **logging** - Logging facility
13. **pathlib** - Object-oriented filesystem paths
14. **unittest** - Unit testing framework

## 🚀 Installation

1. **Clone or Download** the project files to your local machine
2. **Navigate** to the project directory:
   ```bash
   cd school-python-project-v2
   ```
3. **Verify Python Version**:
   ```bash
   python --version
   ```
   Ensure you have Python 3.8 or higher installed.

## 📖 Usage

### Quick Start

1. **Create Sample Data**:

   ```bash
   python sports_analyzer.py --create-sample
   ```

   This creates two sample CSV files: `sample_players.csv` and `sample_games.csv`

2. **Generate League Report**:

   ```bash
   python sports_analyzer.py --players sample_players.csv --games sample_games.csv --league-report
   ```

3. **Generate Team Report**:
   ```bash
   python sports_analyzer.py --players sample_players.csv --games sample_games.csv --team-report "Arsenal"
   ```

### Command Line Options

| Option                | Description                                   | Example                      |
| --------------------- | --------------------------------------------- | ---------------------------- |
| `--create-sample`     | Create sample CSV files for testing           | `--create-sample`            |
| `--players FILE`      | Path to players CSV file                      | `--players data/players.csv` |
| `--games FILE`        | Path to games CSV file                        | `--games data/games.csv`     |
| `--team-report TEAM`  | Generate report for specific team             | `--team-report "Arsenal"`    |
| `--league-report`     | Generate comprehensive league report          | `--league-report`            |
| `--prediction-report` | Generate prediction and recommendation report | `--prediction-report`        |
| `--top-players N`     | Show top N performing players                 | `--top-players 10`           |
| `--scoring-trends`    | Analyze scoring trends                        | `--scoring-trends`           |
| `--help`              | Show help message                             | `--help`                     |

### Usage Examples

#### 1. Complete League Analysis

```bash
python sports_analyzer.py --players sample_players.csv --games sample_games.csv --league-report --prediction-report
```

#### 2. Team-Specific Analysis

```bash
python sports_analyzer.py --players sample_players.csv --games sample_games.csv --team-report "Chelsea" --top-players 5
```

#### 3. Scoring Trends Analysis

```bash
python sports_analyzer.py --players sample_players.csv --games sample_games.csv --scoring-trends
```

#### 4. Top Performers Analysis

```bash
python sports_analyzer.py --players sample_players.csv --games sample_games.csv --top-players 10
```

## 📊 Data Format

### Players CSV Format

The players CSV file should contain the following columns:

| Column            | Type    | Description                                           | Required          |
| ----------------- | ------- | ----------------------------------------------------- | ----------------- |
| `name`            | string  | Player's full name                                    | Yes               |
| `team`            | string  | Team name                                             | Yes               |
| `position`        | string  | Player position (Forward, Midfielder, Defender, etc.) | Yes               |
| `games_played`    | integer | Number of games played                                | No (default: 0)   |
| `goals_scored`    | integer | Number of goals scored                                | No (default: 0)   |
| `assists`         | integer | Number of assists                                     | No (default: 0)   |
| `minutes_played`  | integer | Total minutes played                                  | No (default: 0)   |
| `yellow_cards`    | integer | Number of yellow cards                                | No (default: 0)   |
| `red_cards`       | integer | Number of red cards                                   | No (default: 0)   |
| `shots_on_target` | integer | Shots on target                                       | No (default: 0)   |
| `total_shots`     | integer | Total shots taken                                     | No (default: 0)   |
| `pass_accuracy`   | float   | Pass accuracy percentage (0-100)                      | No (default: 0.0) |
| `tackles`         | integer | Number of tackles                                     | No (default: 0)   |
| `interceptions`   | integer | Number of interceptions                               | No (default: 0)   |

### Games CSV Format

The games CSV file should contain the following columns:

| Column                 | Type    | Description                     | Required           |
| ---------------------- | ------- | ------------------------------- | ------------------ |
| `date`                 | string  | Game date (YYYY-MM-DD format)   | Yes                |
| `home_team`            | string  | Home team name                  | Yes                |
| `away_team`            | string  | Away team name                  | Yes                |
| `home_score`           | integer | Home team score                 | Yes                |
| `away_score`           | integer | Away team score                 | Yes                |
| `home_possession`      | float   | Home team possession percentage | No (default: 50.0) |
| `away_possession`      | float   | Away team possession percentage | No (default: 50.0) |
| `home_shots`           | integer | Home team total shots           | No (default: 0)    |
| `away_shots`           | integer | Away team total shots           | No (default: 0)    |
| `home_shots_on_target` | integer | Home team shots on target       | No (default: 0)    |
| `away_shots_on_target` | integer | Away team shots on target       | No (default: 0)    |
| `home_corners`         | integer | Home team corners               | No (default: 0)    |
| `away_corners`         | integer | Away team corners               | No (default: 0)    |
| `home_fouls`           | integer | Home team fouls                 | No (default: 0)    |
| `away_fouls`           | integer | Away team fouls                 | No (default: 0)    |
| `home_yellow_cards`    | integer | Home team yellow cards          | No (default: 0)    |
| `away_yellow_cards`    | integer | Away team yellow cards          | No (default: 0)    |
| `home_red_cards`       | integer | Home team red cards             | No (default: 0)    |
| `away_red_cards`       | integer | Away team red cards             | No (default: 0)    |

## 🧪 Testing

### Running Unit Tests

```bash
python test_sports_analyzer.py
```

### Test Coverage

The test suite covers:

- **Player Class**: Data validation, calculations, and properties
- **Game Class**: Match statistics, winner determination, and validation
- **DataProcessor Class**: CSV loading, error handling, and data validation
- **PerformanceAnalyzer Class**: Team statistics, player rankings, and trend analysis
- **ReportGenerator Class**: Report generation and formatting
- **SportsAnalyzerCLI Class**: Command-line interface and argument parsing
- **Integration Tests**: Complete workflow testing

### Test Results

The test suite includes:

- 25+ individual test cases
- Edge case testing
- Error handling validation
- Integration testing
- Mock testing for file operations

## 📁 Project Structure

```
school-python-project-v2/
├── sports_analyzer.py          # Main application file
├── test_sports_analyzer.py     # Unit tests
├── README.md                   # Project documentation
├── USER_GUIDE.md              # User guide
├── TECHNICAL_DOCS.md          # Technical documentation
├── sample_players.csv         # Sample player data (generated)
├── sample_games.csv           # Sample game data (generated)
└── sports_analyzer.log        # Application log file (generated)
```

## 🔧 Technical Architecture

### Class Hierarchy

```
SportsAnalyzerCLI
├── DataProcessor
│   ├── Player (dataclass)
│   └── Game (dataclass)
├── PerformanceAnalyzer
└── ReportGenerator
```

### Key Components

#### 1. Data Models

- **Player**: Represents individual player statistics with validation
- **Game**: Represents match data with winner determination logic

#### 2. Data Processing

- **DataProcessor**: Handles CSV loading, validation, and data management
- **Error Handling**: Graceful handling of invalid data and missing files

#### 3. Analysis Engine

- **PerformanceAnalyzer**: Core analysis algorithms for teams and players
- **Statistical Calculations**: Mean, standard deviation, and trend analysis
- **Ranking Algorithms**: League table generation with multiple criteria

#### 4. Reporting System

- **ReportGenerator**: Creates formatted reports and insights
- **Multiple Report Types**: Team, league, and prediction reports

#### 5. CLI Interface

- **SportsAnalyzerCLI**: Command-line interface with argument parsing
- **Help System**: Comprehensive help and usage examples

## 🎯 Performance Metrics

### Player Performance Score

The application calculates a comprehensive performance score for each player:

```
Performance Score = (Goals × 3) + (Assists × 2) + (Tackles × 0.5) +
                   (Interceptions × 0.5) + (Pass Accuracy × 0.1) -
                   (Yellow Cards × 0.5) - (Red Cards × 2)
```

### Team Statistics

- **Win Rate**: Percentage of games won
- **Goal Difference**: Goals scored minus goals conceded
- **Points**: 3 for win, 1 for draw, 0 for loss
- **Average Pass Accuracy**: Mean pass accuracy of all team players

### League Rankings

Teams are ranked by:

1. **Points** (descending)
2. **Goal Difference** (descending)
3. **Goals For** (descending)

## 🚨 Error Handling

The application implements comprehensive error handling:

### Data Validation Errors

- Invalid numeric values (negative numbers, out-of-range percentages)
- Missing required fields
- Inconsistent data (e.g., possession percentages not totaling 100%)

### File Operation Errors

- Missing CSV files
- Corrupted or invalid CSV format
- Permission errors

### Recovery Mechanisms

- Graceful skipping of invalid data rows
- Detailed error logging
- User-friendly error messages
- Graceful application termination

## 📈 Logging

The application uses Python's logging module with:

- **File Logging**: All operations logged to `sports_analyzer.log`
- **Console Output**: Important messages displayed to user
- **Log Levels**: INFO, WARNING, ERROR for different severity levels
- **Timestamped Entries**: All log entries include timestamps

## 🔮 Future Enhancements

Potential improvements and extensions:

- **Database Integration**: Support for database storage
- **Web API**: RESTful API for web integration
- **Advanced Analytics**: Machine learning predictions
- **Visualization**: Charts and graphs for data visualization
- **Real-time Updates**: Live data processing capabilities
- **Multi-sport Support**: Extend to other sports

## 📞 Support

For questions or issues:

1. Check the documentation files
2. Review the help output: `python sports_analyzer.py --help`
3. Run the test suite to verify functionality
4. Check the log file for detailed error information

---

**Note**: This application is designed for educational purposes and demonstrates advanced Python programming concepts including object-oriented design, data processing, statistical analysis, and comprehensive testing.
