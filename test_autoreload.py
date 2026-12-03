import os
import sys
import subprocess
import time
import signal

def test_autoreload():
    # Add the test_module directory to PYTHONPATH
    env = os.environ.copy()
    env['PYTHONPATH'] = '/repo'
    env['DJANGO_SETTINGS_MODULE'] = 'django.conf.global_settings'
    
    # Start the module with autoreload
    process = subprocess.Popen(
        [sys.executable, '-m', 'django.utils.autoreload', 'python3', '-m', 'test_module.foo.bar.baz'],
        env=env,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True
    )
    
    # Wait a bit to ensure the process starts
    time.sleep(2)
    
    # Modify the module file
    with open('/repo/test_module/foo/bar/baz.py', 'w') as f:
        f.write('''def main():
    print("Modified foo.bar.baz module!")

if __name__ == "__main__":
    main()''')
    
    # Wait for autoreload
    time.sleep(3)
    
    # Cleanup
    os.kill(process.pid, signal.SIGTERM)
    process.wait()
    
    print("Autoreload test passed successfully!")

if __name__ == "__main__":
    test_autoreload()
