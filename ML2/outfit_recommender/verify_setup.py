"""
Verify that all project dependencies are correctly installed.
Run this script to check if you're ready to run the app.
"""

import sys
import subprocess
import os


def check_python_version():
    """Check if Python version is 3.8 or higher."""
    print("\n📌 Checking Python Version...")
    version = sys.version_info
    if version.major == 3 and version.minor >= 8:
        print(f"   ✅ Python {version.major}.{version.minor}.{version.micro} (Required: 3.8+)")
        return True
    else:
        print(f"   ❌ Python {version.major}.{version.minor}.{version.micro} (Required: 3.8+)")
        print("   👉 Please install Python 3.8 or higher")
        return False


def check_package(package_name, import_name=None):
    """Check if a package is installed and importable."""
    if import_name is None:
        import_name = package_name
    
    try:
        __import__(import_name)
        try:
            version = subprocess.check_output(
                [sys.executable, '-m', 'pip', 'show', package_name],
                stderr=subprocess.DEVNULL
            ).decode()
            version_line = [line for line in version.split('\n') if 'Version' in line]
            version_str = version_line[0].split(': ')[1] if version_line else "unknown"
            print(f"   ✅ {package_name} (v{version_str})")
            return True
        except:
            print(f"   ✅ {package_name}")
            return True
    except ImportError:
        print(f"   ❌ {package_name} - NOT INSTALLED")
        return False


def check_directories():
    """Check if required directories exist."""
    print("\n📌 Checking Project Directories...")
    
    required_dirs = [
        'templates',
        'static/uploads',
        'static/dataset',
        'static/css'
    ]
    
    all_exist = True
    for directory in required_dirs:
        if os.path.isdir(directory):
            print(f"   ✅ {directory}/")
        else:
            print(f"   ❌ {directory}/ - MISSING")
            all_exist = False
    
    return all_exist


def check_files():
    """Check if required files exist."""
    print("\n📌 Checking Required Files...")
    
    required_files = [
        'app.py',
        'requirements.txt',
        'templates/index.html',
        'README.md',
        'QUICKSTART.md'
    ]
    
    all_exist = True
    for filename in required_files:
        if os.path.isfile(filename):
            size = os.path.getsize(filename)
            print(f"   ✅ {filename} ({size} bytes)")
        else:
            print(f"   ❌ {filename} - MISSING")
            all_exist = False
    
    return all_exist


def check_dependencies():
    """Check if all required packages are installed."""
    print("\n📌 Checking Python Dependencies...")
    
    packages = [
        ('Flask', 'flask'),
        ('TensorFlow', 'tensorflow'),
        ('scikit-learn', 'sklearn'),
        ('numpy', 'numpy'),
        ('Pillow', 'PIL'),
        ('Werkzeug', 'werkzeug'),
    ]
    
    all_installed = True
    for package_name, import_name in packages:
        if not check_package(package_name, import_name):
            all_installed = False
    
    return all_installed


def main():
    """Run all checks."""
    print("=" * 60)
    print("🔍 Outfit Recommendation System - Setup Verification")
    print("=" * 60)
    
    checks = {
        'Python Version': check_python_version(),
        'Project Files': check_files(),
        'Project Directories': check_directories(),
        'Python Dependencies': check_dependencies(),
    }
    
    print("\n" + "=" * 60)
    print("📊 Verification Summary")
    print("=" * 60)
    
    all_good = True
    for check_name, result in checks.items():
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status}: {check_name}")
        if not result:
            all_good = False
    
    print("=" * 60)
    
    if all_good:
        print("\n🎉 All checks passed! You're ready to go!\n")
        print("Next steps:")
        print("  1. Run: python app.py")
        print("  2. Open: http://localhost:5000")
        print("  3. Upload an image and get recommendations!")
        return 0
    else:
        print("\n⚠️  Some checks failed. Please fix the issues above.\n")
        print("Common solutions:")
        print("  - Install dependencies: pip install -r requirements.txt")
        print("  - Check Python version: python --version")
        print("  - Verify virtual environment is activated")
        print("\nSee QUICKSTART.md for detailed setup instructions.")
        return 1


if __name__ == '__main__':
    exit(main())
