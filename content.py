# -*- coding: utf-8 -*-
"""
All text shown on the website, taken from the project report
"Abnormal Behavior Detection for Road Safety".

Edit this file to change wording, people or figures. No HTML is needed here.
"""

SITE = {
    "title": "Abnormal Behavior Detection for Road Safety",
    "short": "Road Safety Monitoring",
    "tagline": "Computer vision that watches road video, spots hazardous situations and raises the alarm.",
    "degree": "Bachelor of Engineering in Computer Science and Engineering",
    "department": "Department of Computer Science and Engineering",
    "university": "Sandip University, Nashik",
    "pincode": "422213",
    "year": "2026\u201327",
    "guide": "Mr. Anirudha Kolpyakwar",
    "hod": "Dr. Umesh Pawar",
}

# endpoint name, label, url
NAV = [
    ("home", "Home", "/"),
    ("project", "Project", "/project"),
    ("design", "Design", "/design"),
    ("modules", "Modules", "/modules"),
    ("demo", "Live demo", "/demo"),
    ("testing", "Plan and testing", "/testing"),
    ("team", "Team and report", "/team"),
]

# ------------------------------------------------------------------ home ---
ABSTRACT = [
    "The increasing number of road accidents and fatalities worldwide has prompted the need for "
    "advanced safety measures and intelligent systems that monitor and reduce risk on the road. "
    "Abnormal behavior detection plays a pivotal role in road safety by identifying and responding "
    "to potentially hazardous situations in real time.",
    "This project presents an approach to abnormal behavior detection for road safety, using computer "
    "vision, machine learning and deep learning. Video from cameras is analysed to identify and classify "
    "abnormal behavior shown by vehicles, pedestrians and cyclists on the road.",
]

WHY = [
    "Road traffic accidents are a leading cause of death and injury worldwide. The World Health "
    "Organization reports millions of lives lost and countless people left with lifelong disabilities "
    "every year.",
    "Static signage, traffic signals and human enforcement help, but they fall short when something "
    "dynamic and unexpected happens on the road. Data-driven systems can notice such events as they "
    "unfold and respond immediately.",
]

AT_A_GLANCE = [
    ("Input", "Road video from a recorded file or camera"),
    ("Method", "CNN frame classification; YOLO studied for object detection"),
    ("Modules", "Accident, crowd, speed breaker and traffic sign"),
    ("Built with", "Python, OpenCV, TensorFlow/Keras, Flask"),
    ("Team", "Five students, one guide"),
]

# ---------------------------------------------------------------- project ---
INTRO = [
    "Road safety is a critical concern globally. Abnormal behavior detection represents a pivotal "
    "area of research and development in the effort to reduce accidents and save lives. It relies on "
    "technological advances and data-driven approaches to address one of the most pressing public "
    "health challenges worldwide.",
    "By harnessing these technologies, such systems aim to make roads safer, save lives and create "
    "more efficient and sustainable transportation.",
]

PROBLEM = (
    "To develop a system that can effectively detect and respond to abnormal driving behaviors on "
    "the road, in order to improve road safety. A successful deployment can reduce accidents caused "
    "by driver-related factors and contributes to a more complete approach to road safety that "
    "combines technology, data analysis and driver awareness."
)

AIMS = [
    "Significantly reduce the number of road accidents by promptly identifying and responding to abnormal behavior of vehicles, pedestrians and cyclists.",
    "Prevent injuries and fatalities caused by road accidents.",
    "Support compliance with traffic laws by giving real-time feedback and alerts for behavior that endangers the road user or others.",
]

OBJECTIVES = [
    ("Abnormal traffic patterns",
     "Analyse historical data to identify sudden changes in traffic flow and unexpected congestion."),
    ("Wrong-way driving",
     "Cameras and sensors detect vehicles travelling in the wrong direction. Alerts go to the authorities and nearby drivers to prevent head-on collisions."),
    ("Accident detection and response",
     "Identify accidents, breakdowns and other incidents quickly, so emergency services can be alerted and traffic managed."),
    ("Speeding detection",
     "Monitor vehicle speeds and detect excessive speeding, with alerts to law enforcement or traffic management systems."),
]

SCOPE = (
    "The scope covers a wide range of technologies and methods for identifying and reducing unusual "
    "or dangerous behavior on the road. Accident detection monitors roads and intersections for "
    "accidents, congestion and other incidents that disrupt traffic or endanger lives. Crowd "
    "detection does the same for gatherings at roads and junctions. The scope keeps growing as the "
    "technology advances."
)

USERS = (
    "Basic computer knowledge is enough to use the application: using a mouse or keyboard and an "
    "internet browser. The interface is designed to guide the user."
)

ASSUMPTIONS = [
    ("Data quality", "The model depends on the quality and quantity of data. Data must represent normal and abnormal behavior, be well labelled and be free of bias."),
    ("Preprocessing", "Images need a consistent size and resolution. Other data may need normalisation or scaling."),
    ("Compute", "Training a CNN is expensive. Powerful GPUs or specialised hardware make training efficient."),
    ("Definition of abnormal", "What counts as abnormal behavior must be defined clearly, because it decides how data is labelled and how the model is evaluated."),
]

DEPENDENCIES = [
    ("Deep learning framework", "TensorFlow, PyTorch or Keras, to build, train and deploy the CNN."),
    ("Libraries", "NumPy and Pandas for data, Matplotlib for plots and OpenCV for computer vision."),
    ("Hardware", "GPUs or TPUs are ideal for training on large datasets."),
]

LITERATURE = [
    {
        "authors": "Cem Direkoglu",
        "topic": "Abnormal crowd event detection in surveillance video",
        "text": "Targets panic and escape behavior caused by violent events and natural disasters. Optical-flow "
                "vectors give a motion information image (MII) for each frame, and a CNN is trained on these "
                "images to separate normal from abnormal crowd behavior. Experiments on the UMN and PETS2009 "
                "datasets give the best results among compared methods.",
        "tag": "CNN, optical flow",
    },
    {
        "authors": "Daxin Tian, Chuang Zhang, Xuting Duan and Xixian Wang",
        "topic": "Automatic car accident detection",
        "text": "Automatic detection shortens response time for rescue agencies and nearby vehicles. The authors "
                "build a new image dataset, CAD-CVIS, with many accident types, weather conditions and "
                "locations, and a deep network, YOLO-CA, that detects accidents using Cooperative Vehicle "
                "Infrastructure Systems and machine vision.",
        "tag": "YOLO, machine vision",
    },
]

FUNCTIONAL = (
    "Provide a user-friendly, interactive interface that follows usual standards, so the user can "
    "select a module, supply video and see detection results without training."
)

NONFUNCTIONAL = [
    ("Performance", "High speed: tasks run in parallel to give a quick response. Accuracy: results are correct and shown in the format the user needs."),
    ("Safety", "The application is built in modules, so errors are easy to find and fix and new features are easy to add."),
    ("Security", "An administrator has full access to resolve issues. A normal user can read information and edit only personal information. Account security needs a proper login mechanism."),
]

QUALITY = [
    ("Functionality", "Does the work it was built for."),
    ("Performance", "Response time, utilisation and throughput."),
    ("Security", "Resists unauthorised use while serving legitimate users."),
    ("Availability", "Time the system is up, time between failures and time to recover."),
    ("Usability", "Ease of use and of training end users."),
    ("Interoperability", "Ability of systems to cooperate at run time."),
]

SOFTWARE_REQ = [
    ("Operating system", "Windows 10"),
    ("Language", "Python"),
    ("Database", "MySQL"),
    ("Vision library", "OpenCV (Python)"),
    ("Environment", "Anaconda (v3.6) with NumPy, Pandas and Matplotlib"),
]

HARDWARE_REQ = [
    ("Processor", "Intel Core i3 (minimum)"),
    ("Speed", "2.0 GHz (minimum)"),
    ("RAM", "2 GB (minimum)"),
    ("Hard disk", "20 GB (minimum)"),
    ("Camera", "5 MP"),
]

# ----------------------------------------------------------------- design ---
ARCH_STEPS = [
    ("Input", "Video dataset or camera feed is the input."),
    ("Database", "Videos and results are stored."),
    ("Pre-processing", "Video to frame extraction, resizing, normalisation and noise handling."),
    ("Feature extraction", "Colour features (RGB), motion features and normalisation."),
    ("Classification", "CNN training with an 80% / 20% train and test split."),
    ("CNN working", "Conv2D, max pooling and fully connected layers."),
    ("Detection", "Normal or abnormal activity is detected."),
    ("User", "The user sees the result and receives alerts."),
]

PIPELINE = [
    ("Read a frame", "Frames are read from the video one by one."),
    ("Resize", "Each frame is resized to 64 \u00d7 64 pixels."),
    ("Grayscale", "Colour is dropped, leaving one channel."),
    ("Normalise", "Pixel values are scaled to the range 0 to 1."),
    ("Classify", "The CNN returns probabilities for two classes."),
    ("Decide", "A probability of 0.5 or more marks the frame as a detection."),
    ("Respond", "The frame is annotated and an alert is raised."),
]

CNN_TEXT = [
    "A Convolutional Neural Network (CNN) is a deep learning algorithm that takes an input image, "
    "assigns importance through learnable weights and biases to parts of the image, and tells one "
    "from another. It needs far less pre-processing than other classification algorithms, because "
    "with enough training it learns the filters that older methods hand-engineered.",
    "Its structure resembles the connectivity of neurons in the human visual cortex. Each neuron "
    "responds only to a restricted region called its receptive field, and many such fields overlap "
    "to cover the whole visual area.",
]

CNN_STEPS = [
    "Gather a dataset of labelled images relevant to the task.",
    "Define the architecture: number and type of layers (convolution, pooling, fully connected) and their settings such as kernel size, stride and padding.",
    "Initialise weights and biases, then pass the training data through the network one batch at a time.",
    "Keep monitoring the model in production, because the data it sees can change over time.",
]

# Verified from the trained accident model file (abnormalevent.h5)
CNN_MODEL = [
    ("Input", "64 \u00d7 64 \u00d7 1", "Grayscale frame"),
    ("Conv2D", "64 filters, 3 \u00d7 3, ReLU", "Learns edges and shapes"),
    ("Conv2D", "32 filters, 3 \u00d7 3, ReLU", "Learns higher-level patterns"),
    ("Flatten", "-", "Turns feature maps into a vector"),
    ("Dense", "2 units, softmax", "Normal vs abnormal probability"),
]

YOLO_TEXT = (
    "YOLO (You Only Look Once) is an object detection algorithm. It divides the input image into a "
    "grid and predicts bounding boxes and class probabilities for each cell, using a single "
    "convolutional network in one pass. That makes it fast enough for real-time use."
)

YOLO_STEPS = [
    ("Divide the image", "Split the input into an S \u00d7 S grid."),
    ("Predict boxes", "Each grid cell predicts a fixed number of bounding boxes with confidence scores."),
    ("Predict classes", "Each box gets probabilities for the different classes."),
    ("Non-max suppression", "Keep boxes with high confidence and drop overlapping duplicates."),
    ("Output", "Final boxes with class labels and confidence scores."),
]

DIAGRAMS = [
    {"id": "dfd0", "title": "DFD level 0", "src": "dfd-level-0.jpg",
     "alt": "Level 0 data flow diagram. A user and a database exchange registration, validation, details and login messages with one central process, Abnormal Behaviour Detection for Road Safety.",
     "caption": "The context diagram: one process, with the user and the database as outside entities."},
    {"id": "dfd1", "title": "DFD level 1", "src": "dfd-level-1.jpg",
     "alt": "Level 1 data flow diagram showing user registration, login, validation and the abnormal behaviour detection process connected to a database.",
     "caption": "Level 1 expands registration, login and validation around the detection process."},
    {"id": "usecase", "title": "Use case", "src": "use-case.jpg",
     "alt": "Use case diagram. A user takes part in steps from video input and pre-processing to CNN training, performance analysis and detection of a speed breaker, with a database on the right.",
     "caption": "From input video and frame separation to model training and detection."},
    {"id": "activity", "title": "Activity", "src": "activity.jpg",
     "alt": "Activity diagram from login and dataset upload through image sequence, noise cancellation, background subtraction, CNN analysis and classifier matching to the output.",
     "caption": "Activity flow from login to the detection output."},
    {"id": "class", "title": "Class", "src": "class-diagram.jpg",
     "alt": "Class diagram with User, Upload video or live camera, Pre-processing and feature extraction, Model training, Output and Result classes.",
     "caption": "Main classes: user, upload, pre-processing, model training, output and result."},
    {"id": "sequence", "title": "Sequence", "src": "sequence.jpg",
     "alt": "Sequence diagram between User, Login, Classification and System covering login, upload, pre-processing, feature extraction, classification, training and testing split and output.",
     "caption": "Message order between the user, login, classification and the system."},
]

TOOLS = [
    ("Python and OpenCV", "Python is the language of the project. OpenCV reads video, resizes frames and draws the annotated output."),
    ("TensorFlow and Keras", "Build, load and run the convolutional neural network models."),
    ("Anaconda", "Open-source Python distribution that simplifies package management and comes with NumPy, Pandas and Matplotlib."),
    ("Spyder", "Scientific IDE for editing and debugging code, with a variable explorer and an interactive console."),
    ("Windows", "Platform for development and deployment, with support for TensorFlow and PyTorch."),
]

WEB_STACK = [
    ("Flask", "Serves the pages and the detection API."),
    ("Jinja2", "Builds each page from the report content."),
    ("SQLite", "Stores the history of detection runs."),
    ("HTML, CSS, JavaScript", "The interface, including the live video view."),
]

# ---------------------------------------------------------------- modules ---
MODULES = [
    {
        "id": "accident",
        "name": "Accident and abnormal event detection",
        "short": "Accident",
        "color": "red",
        "summary": "Flags accidents and abnormal traffic events in road video.",
        "body": [
            "Each video frame is classified as normal or abnormal. When an abnormal event such as an accident or traffic caused by a wrong-way vehicle appears, the frame is marked in red and an alert is raised.",
            "On the live demo, an SMS can be sent to emergency contacts when an accident is flagged.",
        ],
        "model": "abnormalevent.h5",
        "figures": [
            {"src": "wrong-side-normal.jpg", "alt": "Road scene with a green label reading Normal Event Detected.", "caption": "Normal event detected"},
            {"src": "wrong-side-detected.jpg", "alt": "Road scene with a red label reading Traffic due to Wrong way and a red mark on a vehicle.", "caption": "Wrong-side event detected"},
        ],
    },
    {
        "id": "crowd",
        "name": "Crowd detection",
        "short": "Crowd",
        "color": "amber",
        "summary": "Watches roads and junctions for crowds and abnormal gatherings.",
        "body": [
            "Monitors roads and intersections for build-up of people that could disrupt traffic or endanger lives. Frames are labelled Crowd Detected or Normal Activity.",
            "A mail alert can be sent when a crowd is detected.",
        ],
        "model": "Model2.h5",
        "figures": [],
    },
    {
        "id": "speed",
        "name": "Speed breaker and pothole detection",
        "short": "Speed breaker",
        "color": "green",
        "summary": "Marks speed breakers and potholes ahead of the vehicle.",
        "body": [
            "Finds speed breakers and potholes in front of the vehicle and draws a labelled box around each. Early warning gives the driver time to slow down.",
        ],
        "model": "model.h5",
        "figures": [
            {"src": "pothole.jpg", "alt": "Wet road with two yellow boxes labelled pothole.", "caption": "Potholes detected"},
            {"src": "speed-breaker.jpg", "alt": "Car approaching a speed breaker with a box labelled Speedbreaker.", "caption": "Speed breaker detected"},
        ],
    },
    {
        "id": "traffic",
        "name": "Traffic sign recognition",
        "short": "Traffic sign",
        "color": "blue",
        "summary": "Recognises traffic signs such as speed limits.",
        "body": [
            "Detects a traffic sign in the camera view and shows its meaning, for example a 30 km/h limit. When no sign is in view it shows None.",
            "This module runs as its own detector window on the computer that hosts the site.",
        ],
        "model": "detect_sign.py",
        "figures": [
            {"src": "sign-30kmh.jpg", "alt": "A phone showing a 30 km/h speed limit sign inside a blue detection box labelled 30km.", "caption": "30 km sign detected"},
            {"src": "sign-none.jpg", "alt": "Detection box over a plain wall labelled None.", "caption": "No sign in view"},
        ],
    },
]

LAUNCHER_FIGURE = {
    "src": "launcher-screen.jpg",
    "alt": "Desktop launcher titled Abnormal Event Detection System with buttons for Wrong Side Detection, Traffic Sign, Crowd Detection, Speed Breaker and Road Pothole, and Exit, over a photo of traffic.",
    "caption": "The desktop launcher from the report. The website brings every module to one page.",
}

# ---------------------------------------------------------------- testing ---
EFFORT = [
    ("Analysis of existing systems and comparison with the proposed one", "4 weeks", "", ""),
    ("Literature survey", "1 week", "", ""),
    ("Designing and planning", "2 weeks", "", ""),
    ("System flow", "1 week", "", ""),
    ("Designing modules and their deliverables", "2 weeks", "Module design document", ""),
    ("Implementation", "7 weeks", "Primary system", ""),
    ("Testing", "4 weeks", "Test reports", "Formal"),
    ("Documentation", "2 weeks", "Complete project report", "Formal"),
]

PHASES = [
    ("Phase 1", "Analysis", "Analyse the information given in the IEEE paper."),
    ("Phase 2", "Literature survey", "Collect raw data and elaborate on the literature survey."),
    ("Phase 3", "Design", "Assign the modules and design the process flow control."),
    ("Phase 4", "Implementation", "Implement the code for all modules and integrate them."),
    ("Phase 5", "Testing", "Test the code and check that the whole process works properly."),
    ("Phase 6", "Documentation", "Prepare the document with the conclusion and future enhancement."),
]

RISK = [
    {
        "title": "Risk mitigation",
        "lead": "Reduce the likelihood and impact of risks tied to road safety.",
        "items": [
            ("Algorithm selection and training", "Use CNNs to recognise patterns and classify images, and YOLO for real-time object detection. Retrain regularly with diverse, current data."),
            ("System integration", "Integrate CNN and YOLO into existing monitoring systems with smooth communication between components, for quick responses."),
            ("Data quality and management", "Strict protocols for data collection. Use anonymised, aggregated data to protect privacy."),
        ],
    },
    {
        "title": "Risk monitoring",
        "lead": "Keep watching the system to find and assess new risks.",
        "items": [
            ("Reporting", "Reports that visualise detection results, and periodic reports on performance, detected risks and responses."),
            ("Performance metrics", "Track detection accuracy, false positives and negatives, and response time, and refine them regularly."),
        ],
    },
    {
        "title": "Risk management",
        "lead": "Act on identified risks to limit impact and prevent repeats.",
        "items": [
            ("Incident response", "Protocols for incidents the system detects, including coordination with emergency services. Document each incident, the response and the outcome."),
            ("Continuous improvement", "Review incident data for patterns and update algorithms and strategies from lessons learned."),
            ("Stakeholder collaboration", "Work with law enforcement, city planners and the community, and share insights to improve road safety."),
        ],
    },
]

TEST_TYPES = [
    ("Unit testing", "Tests individual units after they are complete and before integration. Checks that internal logic works and that inputs give valid outputs."),
    ("Integration testing", "Checks that integrated components run as one program and exposes problems that come from combining them."),
    ("Functional testing", "Black-box testing that the functions in the system requirements work."),
    ("System testing", "GUI testing first, then integration testing, then high-level test cases and major scenarios, using varied inputs and outputs."),
    ("Performance testing", "Checks speed and effectiveness against the performance requirements."),
    ("Usability testing", "Evaluates from the client's side how easy the interface is to learn, use and like."),
    ("Acceptance testing", "Confirms that the delivered product meets the requirements and works as the customer expects."),
]

# (case, passed)
TESTS_CNN = [
    ("Classifies an image with a single object", True),
    ("Handles multiple objects in an image", False),
    ("Handles varying lighting conditions", True),
    ("Handles different orientations of objects", True),
    ("Handles objects at different scales", True),
    ("Handles occluded objects", False),
    ("Classifies images with complex backgrounds", False),
    ("Handles noisy backgrounds", True),
]

TESTS_YOLO = [
    ("Detects objects in daytime images", True),
    ("Detects objects in nighttime images", False),
    ("Handles several objects of the same class", True),
    ("Identifies small objects", True),
    ("Detects objects in crowded scenes", True),
    ("Handles objects at different distances from the camera", True),
]

# ------------------------------------------------------------------- team ---

TEAM = [
    {"name": "Vinayak Prajapati", "prn": "230105131291", "role": "Team Leader"},
    {"name": "Rahul Kharat", "prn": "230105131289", "role": "Team Member"},
    {"name": "Parth Patne", "prn": "230105131271", "role": "Team Member"},
    {"name": "Jay Kothavade", "prn": "230105131302", "role": "Team Member"},
    {"name": "Shrutika Kamble", "prn": "220105132162", "role": "Team Member"},
]


ACKNOWLEDGEMENT = [
    "We take this opportunity to thank everyone who supported this project from the first stage. We are "
    "grateful to our internal project guide, Mr. Anirudha Kolpyakwar, for timely and precious guidance, and "
    "for reviewing the whole project with painstaking effort.",
    "We thank our H.O.D., Dr. Umesh Pawar, for continuous encouragement, support and guidance at every stage, "
    "and our friends who helped us prepare the project.",
]

CONCLUSION = (
    "Abnormal behavior detection for road safety is a transformative approach to the pressing problem of road "
    "accidents and fatalities. It uses sensor technology, machine learning and computer vision to identify and "
    "respond to abnormal behavior by vehicles, pedestrians and cyclists. These systems contribute to safer, "
    "more reliable roads. Successful deployment also needs a balanced approach to ethical, legal and privacy "
    "questions, and smooth integration with existing transport infrastructure."
)

FUTURE = (
    "The future of abnormal behavior detection for road safety lies in bringing together cutting-edge "
    "technologies, collaboration between stakeholders and a focus on comprehensive, intelligent and ethical "
    "solutions. As these technologies evolve, they will play a pivotal role in making roads safer for everyone."
)

REFERENCES = [
    "J. Redmon, S. Divvala, R. Girshick and A. Farhadi, \u201cYou only look once: Unified, real-time object detection,\u201d in Proc. IEEE Conf. Comput. Vis. Pattern Recognit., 2016, pp. 779\u2013788.",
    "H. R. Shahdoosti and Z. Rahemi, \u201cEdge-preserving image denoising using a deep convolutional neural network,\u201d Signal Process., vol. 159, pp. 20\u201332.",
    "C. Direkoglu, work on abnormal crowd event detection in surveillance videos using motion information images and a CNN, evaluated on the UMN and PETS2009 datasets.",
    "D. Tian, C. Zhang, X. Duan and X. Wang, work on automatic car accident detection using Cooperative Vehicle Infrastructure Systems and machine vision (CAD-CVIS dataset, YOLO-CA).",
]
