/* =====================================================
   AARLP — THREE.JS INTERACTIVE EXPERIENCE
===================================================== */

import * as THREE from
    'https://cdn.jsdelivr.net/npm/three@0.180.0/build/three.module.js';


document.addEventListener("DOMContentLoaded", () => {

    /* ==========================================
       01. INITIALIZATION
    ========================================== */

    const body = document.body;

    const form = document.querySelector("form");

    const headings = document.querySelectorAll("h1");

    const reduceMotion = window.matchMedia(
        "(prefers-reduced-motion: reduce)"
    ).matches;

    const isMobile = window.matchMedia(
        "(max-width: 760px)"
    ).matches;


    /* ==========================================
       02. PAGE ENTRANCE
    ========================================== */

    body.classList.add("page-loaded");

    if (form) {
        form.classList.add("form-animated");
    }

    headings.forEach((heading, index) => {

        heading.style.animationDelay =
            `${index * 0.2}s`;

        heading.classList.add("heading-animated");

    });


    /* ==========================================
       03. THREE.JS BACKGROUND
    ========================================== */

    if (!isMobile) {

        const canvas = document.createElement("canvas");

        canvas.id = "three-background";

        body.prepend(canvas);


        const scene = new THREE.Scene();


        const camera = new THREE.PerspectiveCamera(
            45,
            window.innerWidth / 2 / window.innerHeight,
            0.1,
            100
        );

        camera.position.z = 5;


        /* Renderer */

        let renderer;

        try {

            renderer = new THREE.WebGLRenderer({
                canvas: canvas,
                alpha: true,
                antialias: true
            });

        } catch (error) {

            console.error("Three.js initialization failed:", error);

            canvas.remove();

            return;

        }


        renderer.setPixelRatio(
            Math.min(window.devicePixelRatio, 1.75)
        );

        renderer.setSize(
            window.innerWidth / 2,
            window.innerHeight
        );


        /* ======================================
           04. 3D SPHERE
        ====================================== */

        const sphereGroup = new THREE.Group();

        scene.add(sphereGroup);


        const sphereGeometry = new THREE.SphereGeometry(
            1.15,
            64,
            64
        );


        const sphereMaterial = new THREE.MeshBasicMaterial({

            color: 0x087da8,

            wireframe: true,

            transparent: true,

            opacity: 0.45

        });


        const sphere = new THREE.Mesh(
            sphereGeometry,
            sphereMaterial
        );

        sphereGroup.add(sphere);


        /* Inner sphere */

        const innerGeometry = new THREE.SphereGeometry(
            0.88,
            48,
            48
        );


        const innerMaterial = new THREE.MeshBasicMaterial({

            color: 0x24b3f0,

            transparent: true,

            opacity: 0.10

        });


        const innerSphere = new THREE.Mesh(
            innerGeometry,
            innerMaterial
        );

        sphereGroup.add(innerSphere);


        /* ======================================
           05. LIGHTING
        ====================================== */

        const ambientLight = new THREE.AmbientLight(
            0x3bc5ff,
            1.5
        );

        scene.add(ambientLight);


        const pointLight = new THREE.PointLight(
            0x24b3f0,
            8,
            10
        );

        pointLight.position.set(2, 2, 3);

        scene.add(pointLight);


        /* ======================================
           06. FLOATING PARTICLES
        ====================================== */

        const particleCount = 350;

        const positions = new Float32Array(
            particleCount * 3
        );


        for (let i = 0; i < particleCount; i++) {

            const index = i * 3;

            positions[index] =
                (Math.random() - 0.5) * 8;

            positions[index + 1] =
                (Math.random() - 0.5) * 6;

            positions[index + 2] =
                (Math.random() - 0.5) * 5;

        }


        const particleGeometry =
            new THREE.BufferGeometry();

        particleGeometry.setAttribute(
            "position",
            new THREE.BufferAttribute(positions, 3)
        );


        const particleMaterial =
            new THREE.PointsMaterial({

                color: 0x39bdf5,

                size: 0.018,

                transparent: true,

                opacity: 0.65

            });


        const particles = new THREE.Points(
            particleGeometry,
            particleMaterial
        );

        scene.add(particles);


        /* ======================================
           07. MOUSE INTERACTION
        ====================================== */

        let mouseX = 0;

        let mouseY = 0;


        window.addEventListener("pointermove", (event) => {

            mouseX =
                (event.clientX / window.innerWidth) * 2 - 1;

            mouseY =
                (event.clientY / window.innerHeight) * 2 - 1;

        }, { passive: true });


        /* ======================================
           08. ANIMATION LOOP
        ====================================== */

        const clock = new THREE.Clock();

        let animationFrame;


        function animate() {

            animationFrame = requestAnimationFrame(animate);

            const elapsed = clock.getElapsedTime();


            /* Sphere rotation */

            sphere.rotation.y = elapsed * 0.18;

            sphere.rotation.x =
                Math.sin(elapsed * 0.3) * 0.12;


            innerSphere.rotation.y =
                -elapsed * 0.1;


            /* Mouse-responsive rotation */

            sphereGroup.rotation.y +=
                (mouseX * 0.18 -
                    sphereGroup.rotation.y) * 0.025;

            sphereGroup.rotation.x +=
                (-mouseY * 0.15 -
                    sphereGroup.rotation.x) * 0.025;


            /* Floating movement */

            sphereGroup.position.y =
                Math.sin(elapsed * 0.65) * 0.12;


            /* Particle movement */

            particles.rotation.y = elapsed * 0.018;

            particles.rotation.x = elapsed * 0.008;


            /* Light animation */

            pointLight.intensity =
                7 + Math.sin(elapsed * 1.5) * 1.5;


            renderer.render(scene, camera);

        }


        if (!reduceMotion) {

            animate();

        } else {

            renderer.render(scene, camera);

        }


        /* ======================================
           09. RESPONSIVE RESIZE
        ====================================== */

        window.addEventListener("resize", () => {

            const mobile = window.matchMedia(
                "(max-width: 760px)"
            ).matches;

            if (mobile) {

                cancelAnimationFrame(animationFrame);

                return;

            }


            camera.aspect =
                window.innerWidth / 2 / window.innerHeight;

            camera.updateProjectionMatrix();


            renderer.setSize(
                window.innerWidth / 2,
                window.innerHeight
            );

        });


    }


    /* ==========================================
       10. FORM 3D TILT
    ========================================== */

    if (
        form &&
        !reduceMotion &&
        window.matchMedia("(pointer: fine)").matches
    ) {

        form.addEventListener("pointermove", (event) => {

            const rect = form.getBoundingClientRect();

            const x =
                (event.clientX - rect.left) / rect.width;

            const y =
                (event.clientY - rect.top) / rect.height;


            const rotateY = (x - 0.5) * 5;

            const rotateX = (0.5 - y) * 5;


            form.style.transform = `
                perspective(1200px)
                rotateX(${rotateX}deg)
                rotateY(${rotateY}deg)
                translateY(-3px)
            `;

        });


        form.addEventListener("pointerleave", () => {

            form.style.transform = "";

        });

    }


    /* ==========================================
       11. MOUSE FOLLOWING GLOW
    ========================================== */

    if (!reduceMotion) {

        document.addEventListener("pointermove", (event) => {

            const x =
                (event.clientX / window.innerWidth) * 100;

            const y =
                (event.clientY / window.innerHeight) * 100;


            body.style.setProperty("--mouse-x", `${x}%`);

            body.style.setProperty("--mouse-y", `${y}%`);

        }, { passive: true });

    }

});