            function calculateSum() {
            let sum = 0;
            const checkboxes = document.querySelectorAll('input[checked="checked"]:checked');

            checkboxes.forEach(checkbox => {
                sum += parseFloat(checkbox.value);
            });

            document.getElementById('totalSum').textContent = sum;

            }
