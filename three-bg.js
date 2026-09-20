/* ==========================================================================
   THREE.JS 3D CYBER DATA BACKGROUND SCENE
   Interactive Particle Core, Data Matrix Node Geometry, Mouse Parallax
   ========================================================================== */

(function init3DScene() {
    const container = document.getElementById('canvas-container');
    if (!container) return;

    // 1. Scene, Camera, Renderer Setup
    const scene = new THREE.Scene();
    const camera = new THREE.PerspectiveCamera(
        60,
        window.innerWidth / window.innerHeight,
        0.1,
        1000
    );
    camera.position.z = 30;

    const renderer = new THREE.WebGLRenderer({ alpha: true, antialias: true });
    renderer.setSize(window.innerWidth, window.innerHeight);
    renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
    container.appendChild(renderer.domElement);

    // 2. Interactive Data Sphere (Particle Cloud)
    const particleCount = 1200;
    const geometry = new THREE.BufferGeometry();
    const positions = new Float32Array(particleCount * 3);
    const colors = new Float32Array(particleCount * 3);

    const cyanColor = new THREE.Color(0x00f2fe);
    const violetColor = new THREE.Color(0x7928ca);
    const emeraldColor = new THREE.Color(0x00dfa2);

    for (let i = 0; i < particleCount; i++) {
        // Spherical distribution
        const u = Math.random();
        const v = Math.random();
        const theta = u * 2.0 * Math.PI;
        const phi = Math.acos(2.0 * v - 1.0);
        const r = 18 + Math.random() * 8;

        const x = r * Math.sin(phi) * Math.cos(theta);
        const y = r * Math.sin(phi) * Math.sin(theta);
        const z = r * Math.cos(phi);

        positions[i * 3] = x;
        positions[i * 3 + 1] = y;
        positions[i * 3 + 2] = z;

        // Color interpolation
        const mixFactor = Math.random();
        let particleColor;
        if (mixFactor < 0.5) {
            particleColor = cyanColor.clone().lerp(violetColor, mixFactor * 2);
        } else {
            particleColor = violetColor.clone().lerp(emeraldColor, (mixFactor - 0.5) * 2);
        }

        colors[i * 3] = particleColor.r;
        colors[i * 3 + 1] = particleColor.g;
        colors[i * 3 + 2] = particleColor.b;
    }

    geometry.setAttribute('position', new THREE.BufferAttribute(positions, 3));
    geometry.setAttribute('color', new THREE.BufferAttribute(colors, 3));

    // Particle Material
    const material = new THREE.PointsMaterial({
        size: 0.25,
        vertexColors: true,
        transparent: true,
        opacity: 0.85,
        blending: THREE.AdditiveBlending
    });

    const particleSystem = new THREE.Points(geometry, material);
    scene.add(particleSystem);

    // 3. Central Wireframe Data Core (Icosahedron & Octahedron)
    const coreGeometry = new THREE.IcosahedronGeometry(8, 1);
    const coreMaterial = new THREE.MeshBasicMaterial({
        color: 0x00f2fe,
        wireframe: true,
        transparent: true,
        opacity: 0.15
    });
    const dataCore = new THREE.Mesh(coreGeometry, coreMaterial);
    scene.add(dataCore);

    const innerGeometry = new THREE.OctahedronGeometry(4, 0);
    const innerMaterial = new THREE.MeshBasicMaterial({
        color: 0x7928ca,
        wireframe: true,
        transparent: true,
        opacity: 0.3
    });
    const innerCore = new THREE.Mesh(innerGeometry, innerMaterial);
    scene.add(innerCore);

    // 4. Floating 3D SQL Data Cubes
    const cubeGroup = new THREE.Group();
    const cubeGeo = new THREE.BoxGeometry(1.2, 1.2, 1.2);
    const cubeMat = new THREE.MeshBasicMaterial({
        color: 0x00f2fe,
        wireframe: true,
        transparent: true,
        opacity: 0.25
    });

    for (let i = 0; i < 25; i++) {
        const cube = new THREE.Mesh(cubeGeo, cubeMat);
        cube.position.set(
            (Math.random() - 0.5) * 50,
            (Math.random() - 0.5) * 50,
            (Math.random() - 0.5) * 30
        );
        cube.rotation.set(
            Math.random() * Math.PI,
            Math.random() * Math.PI,
            0
        );
        cubeGroup.add(cube);
    }
    scene.add(cubeGroup);

    // 5. Mouse Parallax Controller
    let mouseX = 0;
    let mouseY = 0;
    let targetX = 0;
    let targetY = 0;

    window.addEventListener('mousemove', (event) => {
        mouseX = (event.clientX - window.innerWidth / 2) * 0.0008;
        mouseY = (event.clientY - window.innerHeight / 2) * 0.0008;
    });

    // 6. Animation Loop
    const clock = new THREE.Clock();

    function animate() {
        requestAnimationFrame(animate);

        const elapsedTime = clock.getElapsedTime();

        // Smooth mouse rotation easing
        targetX += (mouseX - targetX) * 0.05;
        targetY += (mouseY - targetY) * 0.05;

        // Particle sphere rotation
        particleSystem.rotation.y = elapsedTime * 0.05 + targetX;
        particleSystem.rotation.x = elapsedTime * 0.02 + targetY;

        // Inner core rotation
        dataCore.rotation.y = -elapsedTime * 0.08;
        dataCore.rotation.x = elapsedTime * 0.04;

        innerCore.rotation.y = elapsedTime * 0.12;
        innerCore.rotation.z = elapsedTime * 0.06;

        // Floating cubes motion
        cubeGroup.children.forEach((cube, index) => {
            cube.rotation.x += 0.005;
            cube.rotation.y += 0.008;
            cube.position.y += Math.sin(elapsedTime + index) * 0.01;
        });

        renderer.render(scene, camera);
    }

    animate();

    // 7. Window Resize Handler
    window.addEventListener('resize', () => {
        camera.aspect = window.innerWidth / window.innerHeight;
        camera.updateProjectionMatrix();
        renderer.setSize(window.innerWidth, window.innerHeight);
        renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
    });
})();
