# 🚀 BlitzHDOptimizer

A high-performance hard disk drive optimization utility that combines traditional disk maintenance tools with intelligent analysis and parallel processing capabilities.

## ✨ Features

- **Smart Drive Detection**: Automatically identifies HDDs (non-SSD drives) across different operating systems
- **ML-Inspired Optimization**: Uses K-means clustering to prioritize high-usage sectors during defragmentation
- **Parallel Processing**: Multi-drive operations with threading for improved performance
- **Cross-Platform Support**: Works on Windows, Linux, and macOS
- **Progress Monitoring**: Real-time progress bars with `tqdm` for all operations
- **Comprehensive Reporting**: Generates detailed HTML reports with system metrics
- **Safety First**: Automatic backup of critical data before destructive operations
- **Flexible Profiles**: Fast, balanced, and deep optimization modes

## 🚀 Advanced Features (Unique to BlitzHDOptimizer)

- **SMART Monitoring & Health Analysis**: Real-time drive health monitoring with ML-based scoring
- **Performance Benchmarking**: Sequential and random access performance testing with detailed metrics
- **Advanced Disk Analysis**: File distribution analysis and fragmentation pattern detection
- **Interactive HTML Reports**: Beautiful charts and visualizations using Chart.js
- **Historical Data Tracking**: SQLite database for long-term health and performance monitoring
- **Lifespan Prediction**: ML-powered drive lifespan estimation using historical data
- **Anomaly Detection**: Isolation Forest algorithm for identifying drive health anomalies
- **Continuous Monitoring**: Real-time health monitoring with configurable intervals

## 🔧 Advanced Recovery & Repair Tools

- **Bad Sector Management**: Advanced detection, scanning, and marking of bad sectors
- **Unformat Recovery**: Attempt to recover data from accidentally formatted drives
- **Data Recovery Tools**: Recover deleted files and create forensic disk images
- **Cross-Platform Support**: Works on Windows, Linux, and macOS with platform-specific tools
- **Safety Features**: Multiple confirmation prompts and safety checks for destructive operations
- **Recovery Tracking**: SQLite database for tracking all recovery operations and results

## 🛠️ Installation

### Prerequisites

- Python 3.7 or higher
- Administrator/root privileges (required for disk operations)

### Quick Install

```bash
# Clone the repository
git clone https://github.com/makalin/BlitzHDDOptimizer.git
cd BlitzHDDOptimizer

# Install dependencies
pip install -r requirements.txt
```

### Dependencies

- `psutil` - System and process utilities
- `tqdm` - Progress bars
- `scikit-learn` - Machine learning for sector analysis
- `pytest` - Testing framework (development)

## 🚀 Usage

### Basic Commands

```bash
# Check disk health
python blitz.py check C:

# Defragment disk with optimization
python blitz.py defrag C: --optimize

# Quick format disk
python blitz.py format C: --quick

# All-in-one optimization
python blitz.py all C: --profile fast
```

### Advanced Commands (New!)

```bash
# Check drive health with SMART monitoring
python blitz.py health C: --save

# Continuous health monitoring
python blitz.py health C: --monitor

# Run performance benchmarks
python blitz.py benchmark C: --type all --detailed

# Analyze disk patterns and fragmentation
python blitz.py analyze C: --patterns --distribution

# Generate comprehensive reports with charts
python blitz.py report C: --type comprehensive --include-charts

# Bad sector management and recovery
python blitz.py badsector C: --scan --thorough
python blitz.py badsector C: --mark 123 456 789

# Unformat and data recovery
python blitz.py unformat C: --filesystem NTFS
python blitz.py recovery C: --deleted-files --pattern "*.doc"
python blitz.py recovery C: --create-image disk_image.img
```

### Advanced Options

```bash
# Detect available HDDs
python blitz.py --detect

# Multi-drive operations
python blitz.py --multi check

# Generate detailed reports
python blitz.py defrag C: --report

# Deep optimization profile
python blitz.py all C: --profile deep
```

### Command Reference

| Command | Description | Options |
|---------|-------------|---------|
| `check` | Check disk health | `--fix`, `--verbose` |
| `defrag` | Defragment disk | `--optimize`, `--report` |
| `format` | Format disk | `--quick`, `--filesystem` |
| `health` | SMART monitoring & health analysis | `--monitor`, `--save` |
| `benchmark` | Performance benchmarking | `--type {sequential,random,all}`, `--detailed` |
| `analyze` | Disk pattern analysis | `--patterns`, `--distribution` |
| `report` | Advanced reporting | `--type {basic,comprehensive,health,performance}`, `--include-charts` |
| `badsector` | Bad sector management | `--scan`, `--thorough`, `--mark` |
| `unformat` | Unformat recovery | `--filesystem` |
| `recovery` | Data recovery tools | `--deleted-files`, `--pattern`, `--create-image` |
| `all` | All operations | `--profile {fast,balanced,deep}` |
| `--multi` | Operate on all detected HDDs | |
| `--detect` | List available HDDs | |

## 🔧 How It Works

### Drive Detection
- Uses `psutil` to scan system partitions
- Filters out SSDs using platform-specific detection methods
- Windows: WMIC queries for drive model information
- Linux/macOS: Checks rotational properties in `/sys/block/`

### ML-Inspired Optimization
- Analyzes disk usage patterns and I/O statistics
- Applies K-means clustering to identify "hot" sectors
- Prioritizes defragmentation of high-usage areas
- Improves overall system performance

### Safety Features
- Automatic backup of critical directories before format operations
- User confirmation prompts for destructive operations
- Comprehensive logging of all operations
- Error handling and recovery mechanisms

## 📊 Performance Profiles

### Fast Profile
- Quick disk check without repairs
- Standard defragmentation
- Quick format option
- Ideal for regular maintenance

### Balanced Profile
- Comprehensive disk check with repairs
- Optimized defragmentation
- Standard format
- Good balance of speed and thoroughness

### Deep Profile
- Full disk check with repairs and recovery
- Full optimization defragmentation
- Standard format
- Maximum thoroughness for problematic drives

## 📈 Reports

The tool generates comprehensive HTML reports including:
- Drive capacity and usage statistics
- System resource utilization
- Optimization recommendations
- Timestamp and operation details

Reports are saved as `report_DRIVE_TIMESTAMP.html` in the current directory.

## 🧪 Testing

Run the test suite to ensure everything works correctly:

```bash
# Run all tests
pytest tests/

# Run with coverage
pytest tests/ --cov=blitz --cov-report=html

# Run specific test file
python -m pytest tests/test_drive_detector.py -v
```

## 🔒 Security & Permissions

### Windows
- Run as Administrator for disk operations
- UAC prompts may appear for system commands
- Antivirus software may flag disk operations

### Linux/macOS
- Use `sudo` for disk operations
- Ensure proper permissions for device access
- Some operations may require unmounting drives

## ⚠️ Important Notes

- **Always backup important data** before running optimization tools
- **Format operations are destructive** and will erase all data
- **Run as Administrator/root** for best results
- **Monitor system resources** during intensive operations
- **Test on non-critical drives** first

## 🐛 Troubleshooting

### Common Issues

1. **Permission Denied**
   - Ensure you're running as Administrator/root
   - Check if drives are mounted and accessible

2. **Drive Not Detected**
   - Verify drive is properly connected
   - Check if drive appears in system disk management

3. **Operation Failed**
   - Check log files for detailed error messages
   - Ensure target drive is not in use by other applications

4. **Performance Issues**
   - Close unnecessary applications during optimization
   - Ensure adequate system resources are available

### Log Files

Detailed logs are saved to `blitz_optimizer.log` for debugging and monitoring.

## 🤝 Contributing

We welcome contributions! Please see our contributing guidelines:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Submit a pull request

### Development Setup

```bash
# Install development dependencies
pip install -r requirements.txt

# Install pre-commit hooks
pre-commit install

# Run linting
black blitz.py tests/
flake8 blitz.py tests/
mypy blitz.py
```

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Built with modern Python best practices
- Inspired by traditional disk optimization tools
- Enhanced with machine learning capabilities
- Designed for performance and safety

## 📞 Support

- **Issues**: [GitHub Issues](https://github.com/makalin/BlitzHDDOptimizer/issues)
- **Discussions**: [GitHub Discussions](https://github.com/makalin/BlitzHDDOptimizer/discussions)
- **Wiki**: [Project Wiki](https://github.com/makalin/BlitzHDDOptimizer/wiki)

---

**⚡ BlitzHDDOptimizer - Lightning-fast HDD optimization with intelligence! ⚡**
