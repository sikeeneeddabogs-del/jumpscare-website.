from flask import Flask, render_template_string

app = Flask(__name__)

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Quick Question...</title>
    <style>
        * {
            box-sizing: border-box;
            margin: 0;
            padding: 0;
        }

        body {
            height: 100vh;
            display: flex;
            flex-direction: column;
            justify-content: center;
            align-items: center;
            background-color: #ffe6e8;
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            overflow: hidden;
            text-align: center;
        }

        h1 {
            color: #d63384;
            font-size: 2.5rem;
            margin-bottom: 30px;
            transition: all 0.3s ease;
        }

        .buttons {
            display: flex;
            gap: 20px;
            align-items: center;
            justify-content: center;
            position: relative;
            min-height: 100px;
            width: 100%;
        }

        button {
            padding: 15px 35px;
            font-size: 1.2rem;
            font-weight: bold;
            border: none;
            border-radius: 50px;
            cursor: pointer;
            box-shadow: 0 4px 15px rgba(0, 0, 0, 0.1);
            transition: transform 0.2s ease, font-size 0.2s ease, padding 0.2s ease;
        }

        #yes-btn {
            background-color: #ff4d6d;
            color: white;
        }

        #yes-btn:hover {
            background-color: #ff758f;
            transform: scale(1.05);
        }

        #no-btn {
            background-color: #6c757d;
            color: white;
            position: relative;
        }

        /* Jumpscare Overlay */
        #jumpscare-overlay {
            display: none;
            position: fixed;
            top: 0;
            left: 0;
            width: 100vw;
            height: 100vh;
            background-color: black;
            z-index: 9999;
            justify-content: center;
            align-items: center;
        }

        #jumpscare-overlay img {
            width: 100%;
            height: 100%;
            object-fit: cover;
        }
    </style>
</head>
<body>

    <h1 id="question">last na miss nyo na ba talaga ako?</h1>

    <div class="buttons" id="btn-container">
        <button id="yes-btn" onclick="handleYes()">Yes</button>
        <button id="no-btn" onclick="handleNo()">No</button>
    </div>

    <!-- Jumpscare Container -->
    <div id="jumpscare-overlay">
        <!-- High quality jumpscare image -->
        <img src="https://images.unsplash.com/photo-1509248961158-e54f6934749c?q=80&w=1600&auto=format&fit=crop" alt="BOO!">
    </div>

    <script>
        let noClickCount = 0;
        const maxNoClicks = 5; // Jumpscare triggers on the 5th click

        function handleYes() {
            document.getElementById('question').innerText = "so miss mo talaga yieee. ❤️";
            document.getElementById('btn-container').style.display = "none";
        }

        function handleNo() {
            noClickCount++;

            const noBtn = document.getElementById('no-btn');
            const yesBtn = document.getElementById('yes-btn');

            if (noClickCount < maxNoClicks) {
                // Shrink the No button
                const newScale = 1 - (noClickCount * 0.18);
                noBtn.style.transform = `scale(${newScale})`;
                
                // Grow the Yes button slightly to make it easier to hit
                const yesScale = 1 + (noClickCount * 0.15);
                yesBtn.style.transform = `scale(${yesScale})`;

                // Move the No button around randomly after the second click
                if (noClickCount >= 2) {
                    noBtn.style.position = 'absolute';
                    const randomX = (Math.random() - 0.5) * 300;
                    const randomY = (Math.random() - 0.5) * 200;
                    noBtn.style.left = `calc(50% + ${randomX}px)`;
                    noBtn.style.top = `calc(50% + ${randomY}px)`;
                }
            } else {
                // Trigger Jumpscare on final click
                triggerJumpscare();
            }
        }

        function triggerJumpscare() {
            const overlay = document.getElementById('jumpscare-overlay');
            overlay.style.display = 'flex';

            // Play scary audio using Web Audio API (synthetic scream/shriek)
            const audioCtx = new (window.AudioContext || window.webkitAudioContext)();
            
            const osc = audioCtx.createOscillator();
            const gain = audioCtx.createGain();
            
            osc.type = 'sawtooth';
            osc.frequency.setValueAtTime(800, audioCtx.currentTime);
            osc.frequency.exponentialRampToValueAtTime(100, audioCtx.currentTime + 1.5);
            
            gain.gain.setValueAtTime(1, audioCtx.currentTime);
            gain.gain.exponentialRampToValueAtTime(0.01, audioCtx.currentTime + 1.5);
            
            osc.connect(gain);
            gain.connect(audioCtx.destination);
            
            osc.start();
            osc.stop(audioCtx.currentTime + 1.5);

            // Hide jumpscare after 2 seconds and reset
            setTimeout(() => {
                overlay.style.display = 'none';
                document.getElementById('question').innerText = "HAHHAHAH SIGE NO PA";
                noClickCount = 0;
                
                const noBtn = document.getElementById('no-btn');
                const yesBtn = document.getElementById('yes-btn');
                
                noBtn.style.position = 'relative';
                noBtn.style.left = 'auto';
                noBtn.style.top = 'auto';
                noBtn.style.transform = 'scale(1)';
                yesBtn.style.transform = 'scale(1)';
            }, 2000);
        }
    </script>
</body>
</html>
"""

@app.route('/')
def home():
    return render_template_string(HTML_TEMPLATE)

if __name__ == '__main__':
    app.run(debug=True)