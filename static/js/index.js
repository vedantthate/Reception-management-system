document.addEventListener('DOMContentLoaded', function() {
            // Nurse login form submission
            document.getElementById('nurseLoginForm').addEventListener('submit', function(e) {
                e.preventDefault();
                const username = document.getElementById('nurseUsername').value;
                const password = document.getElementById('nursePassword').value;
                
                if (username === 'nurse' && password === 'nurse') {
                    showNotification('Login successful', 'success');
                    setTimeout(() => {
                        window.location.href = 'nurse-dashboard.html';
                    }, 1000);
                } else {
                    showNotification('Invalid username or password', 'error');
                }
            });
            
            // Doctor login form submission
            document.getElementById('doctorLoginForm').addEventListener('submit', function(e) {
                e.preventDefault();
                const username = document.getElementById('doctorUsername').value;
                const password = document.getElementById('doctorPassword').value;
                
                if (username === 'doctor' && password === 'doctor') {
                    showNotification('Login successful', 'success');
                    setTimeout(() => {
                        window.location.href = 'doctor-dashboard.html';
                    }, 1000);
                } else {
                    showNotification('Invalid username or password', 'error');
                }
            });
        });
        
        function showNotification(message, type) {
            const notification = document.getElementById('notification');
            notification.textContent = message;
            notification.className = 'notification';
            
            if (type === 'error') {
                notification.classList.add('error');
            }
            
            notification.style.display = 'block';
            
            setTimeout(() => {
                notification.style.display = 'none';
            }, 3000);
        }