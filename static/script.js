document.addEventListener('DOMContentLoaded', () => {
    const steps = document.querySelectorAll('.question-step');
    const form = document.getElementById('quizForm');
    let currentStep = 0;

    function showStep(index) {
        steps.forEach((step, i) => {
            if (i === index) {
                step.classList.add('active');
            } else {
                step.classList.remove('active');
            }
        });
    }

    // Initialize first step
    if (steps.length > 0) {
        showStep(currentStep);
    }

    // Handle "Next" buttons
    document.querySelectorAll('.btn-next').forEach(button => {
        button.addEventListener('click', () => {
            // Validate current step
            const currentInputs = steps[currentStep].querySelectorAll('input[type="radio"]');
            let answered = false;
            currentInputs.forEach(input => {
                if (input.checked) answered = true;
            });

            if (!answered) {
                alert("Please select an option to proceed.");
                return;
            }

            currentStep++;
            if (currentStep < steps.length) {
                showStep(currentStep);
            }
        });
    });

    // Highlight selected options
    document.querySelectorAll('.option-label').forEach(label => {
        label.addEventListener('click', function () {
            // Remove selected class from siblings
            const parent = this.parentElement;
            parent.querySelectorAll('.option-label').forEach(sib => sib.classList.remove('selected'));
            // Add to clicked
            this.classList.add('selected');
            // Select the radio button
            const radio = this.querySelector('input[type="radio"]');
            if (radio) radio.checked = true;
        });
    });
});
