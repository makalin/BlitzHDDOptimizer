#!/usr/bin/env python3
"""
Demo script showcasing all advanced features of BlitzHDDOptimizer.

This script demonstrates the new unique tools and functions including:
- SMART monitoring and health analysis
- Performance benchmarking
- Advanced disk analysis
- Comprehensive reporting with charts
"""

import sys
import os
import time
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from blitz import (
    BlitzHDDOptimizer, 
    SmartMonitor, 
    PerformanceBenchmarker, 
    DiskAnalyzer, 
    AdvancedReportGenerator
)


def demo_smart_monitoring():
    """Demonstrate SMART monitoring capabilities."""
    print("\n🔍 SMART Monitoring Demo")
    print("=" * 50)
    
    smart_monitor = SmartMonitor()
    
    # Simulate checking multiple drives
    test_drives = ["C:", "D:", "E:"]
    
    for drive in test_drives:
        print(f"\n📊 Checking {drive}...")
        
        # Get SMART data
        health_metrics = smart_monitor.get_smart_data(drive)
        if health_metrics:
            print(f"   Temperature: {health_metrics.temperature}°C")
            print(f"   Power On Hours: {health_metrics.power_on_hours:,}")
            print(f"   Health Score: {health_metrics.health_score}%")
            print(f"   Risk Level: {health_metrics.risk_level}")
            
            # Calculate advanced metrics
            calculated_score = smart_monitor.calculate_health_score(health_metrics)
            predicted_life = smart_monitor.predict_lifespan(health_metrics)
            
            print(f"   Calculated Score: {calculated_score}%")
            print(f"   Predicted Lifespan: {predicted_life} days")
            
            # Save to database
            smart_monitor.save_health_data(drive, health_metrics)
            print(f"   ✅ Health data saved to database")
        else:
            print(f"   ❌ Could not retrieve SMART data for {drive}")


def demo_performance_benchmarking():
    """Demonstrate performance benchmarking capabilities."""
    print("\n⚡ Performance Benchmarking Demo")
    print("=" * 50)
    
    benchmarker = PerformanceBenchmarker()
    
    # Test drive (use current directory for demo)
    test_drive = "."
    
    print(f"\n🔄 Running sequential benchmark on {test_drive}...")
    seq_results = benchmarker.run_sequential_benchmark(test_drive)
    
    if seq_results:
        print(f"   Read Speed: {seq_results.get('read_speed_mbps', 0)} MB/s")
        print(f"   Write Speed: {seq_results.get('write_speed_mbps', 0)} MB/s")
        print(f"   Test Size: {seq_results.get('test_size_mb', 0)} MB")
    
    print(f"\n🎲 Running random access benchmark on {test_drive}...")
    rand_results = benchmarker.run_random_benchmark(test_drive)
    
    if rand_results:
        print(f"   IOPS: {rand_results.get('iops', 0)}")
        print(f"   Files Created: {rand_results.get('files_created', 0)}")
        print(f"   Random Read Time: {rand_results.get('random_read_time_s', 0)}s")
    
    # Calculate overall performance score
    if seq_results or rand_results:
        all_results = {**seq_results, **rand_results}
        performance_score = benchmarker.calculate_performance_score(all_results)
        print(f"\n📊 Overall Performance Score: {performance_score}/100")


def demo_disk_analysis():
    """Demonstrate advanced disk analysis capabilities."""
    print("\n📁 Advanced Disk Analysis Demo")
    print("=" * 50)
    
    analyzer = DiskAnalyzer()
    
    # Test drive (use current directory for demo)
    test_drive = "."
    
    print(f"\n📊 Analyzing file distribution on {test_drive}...")
    dist_analysis = analyzer.analyze_file_distribution(test_drive)
    
    if dist_analysis:
        print(f"   Total Files: {dist_analysis.get('total_files', 0):,}")
        print(f"   Total Size: {dist_analysis.get('total_size_gb', 0)} GB")
        print(f"   Average File Size: {dist_analysis.get('average_file_size_kb', 0)} KB")
        
        print("\n   Size Distribution:")
        for size_range, percentage in dist_analysis.get('size_distribution', {}).items():
            print(f"     {size_range.title()}: {percentage:.1f}%")
        
        print("\n   Top File Types:")
        for file_type, count in dist_analysis.get('top_file_types', [])[:5]:
            print(f"     {file_type}: {count:,}")
    
    print(f"\n🔍 Detecting fragmentation patterns on {test_drive}...")
    frag_analysis = analyzer.detect_fragmentation_patterns(test_drive)
    
    if frag_analysis:
        print(f"   Fragmentation Score: {frag_analysis.get('fragmentation_score', 0)}/100")
        print(f"   Risk Level: {frag_analysis.get('risk_level', 'UNKNOWN')}")
        
        if frag_analysis.get('indicators'):
            print("\n   Indicators:")
            for indicator in frag_analysis['indicators']:
                print(f"     • {indicator}")
        
        if frag_analysis.get('recommendations'):
            print("\n   Recommendations:")
            for rec in frag_analysis['recommendations']:
                print(f"     • {rec}")


def demo_advanced_reporting():
    """Demonstrate advanced reporting capabilities."""
    print("\n📈 Advanced Reporting Demo")
    print("=" * 50)
    
    report_generator = AdvancedReportGenerator()
    
    # Test drive (use current directory for demo)
    test_drive = "."
    
    print(f"\n📊 Generating comprehensive report for {test_drive}...")
    
    # Simulate some data for the report
    from blitz import DriveHealthMetrics
    
    mock_health = DriveHealthMetrics(
        temperature=45.0,
        power_on_hours=8760,
        reallocated_sectors=0,
        uncorrectable_sectors=0,
        spin_retry_count=0,
        health_score=95.0,
        predicted_lifespan_days=1825,
        risk_level="LOW"
    )
    
    mock_performance = {
        'read_speed_mbps': 150.0,
        'write_speed_mbps': 120.0,
        'iops': 5000,
        'latency_ms': 2.5
    }
    
    mock_analysis = {
        'fragmentation_patterns': {
            'fragmentation_score': 25,
            'risk_level': 'LOW',
            'indicators': ['Drive appears well-organized'],
            'recommendations': ['Continue current maintenance schedule']
        }
    }
    
    filename = report_generator.generate_comprehensive_report(
        test_drive, mock_health, mock_performance, mock_analysis
    )
    
    if filename:
        print(f"   ✅ Comprehensive report generated: {filename}")
        print(f"   📁 Report saved to: {os.path.abspath(filename)}")
    else:
        print(f"   ❌ Failed to generate report")


def demo_integrated_features():
    """Demonstrate integrated features working together."""
    print("\n🚀 Integrated Features Demo")
    print("=" * 50)
    
    optimizer = BlitzHDDOptimizer()
    
    # Test drive (use current directory for demo)
    test_drive = "."
    
    print(f"\n🔍 Running integrated health check on {test_drive}...")
    health_success = optimizer.check_drive_health(test_drive, monitor=False, save=True)
    
    print(f"\n⚡ Running integrated benchmarks on {test_drive}...")
    benchmark_success = optimizer.run_benchmarks(test_drive, 'all', detailed=True)
    
    print(f"\n📁 Running integrated analysis on {test_drive}...")
    analysis_success = optimizer.analyze_disk(test_drive, patterns=True, distribution=True)
    
    print(f"\n📊 Generating integrated report on {test_drive}...")
    report_success = optimizer.generate_advanced_report(test_drive, 'comprehensive', True)
    
    print(f"\n📋 Integration Results:")
    print(f"   Health Check: {'✅' if health_success else '❌'}")
    print(f"   Benchmarking: {'✅' if benchmark_success else '❌'}")
    print(f"   Analysis: {'✅' if analysis_success else '❌'}")
    print(f"   Reporting: {'✅' if report_success else '❌'}")


def main():
    """Main demo function."""
    print("🚀 BlitzHDDOptimizer Advanced Features Demo")
    print("=" * 60)
    print("This demo showcases the unique and advanced features that make")
    print("BlitzHDDOptimizer stand out from other disk optimization tools.")
    print()
    
    try:
        # Run all demos
        demo_smart_monitoring()
        time.sleep(2)
        
        demo_performance_benchmarking()
        time.sleep(2)
        
        demo_disk_analysis()
        time.sleep(2)
        
        demo_advanced_reporting()
        time.sleep(2)
        
        demo_integrated_features()
        
        print("\n🎉 Demo completed successfully!")
        print("\n💡 Key Features Demonstrated:")
        print("   • SMART monitoring with ML-based health scoring")
        print("   • Performance benchmarking with detailed metrics")
        print("   • Advanced disk analysis and fragmentation detection")
        print("   • Interactive HTML reports with charts")
        print("   • SQLite database for historical tracking")
        print("   • Cross-platform compatibility")
        print("   • Machine learning integration")
        
    except KeyboardInterrupt:
        print("\n⏹️  Demo interrupted by user")
    except Exception as e:
        print(f"\n❌ Demo failed with error: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
