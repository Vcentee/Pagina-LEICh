(() => {
    const host = document.getElementById('canal-demonstration');
    if (!host) return;
    const intro = host.parentElement.querySelector('.digital-model-intro');

    const status = document.createElement('span');
    status.className = 'canal-demonstration-status';
    status.textContent = 'Cargando canal hidráulico…';
    host.appendChild(status);

    async function initialize() {
        const [THREE, { GLTFLoader }, { RoomEnvironment }] = await Promise.all([
            import('three'),
            import('three/addons/loaders/GLTFLoader.js'),
            import('three/addons/environments/RoomEnvironment.js')
        ]);

        const scene = new THREE.Scene();
        const camera = new THREE.OrthographicCamera(-1, 1, 1, -1, .01, 1000);
        const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true, powerPreference: 'high-performance' });
        renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
        renderer.setClearColor(0x000000, 0);
        renderer.outputColorSpace = THREE.SRGBColorSpace;
        renderer.toneMapping = THREE.AgXToneMapping;
        renderer.toneMappingExposure = 1.05;
        renderer.shadowMap.enabled = true;
        renderer.shadowMap.type = THREE.PCFSoftShadowMap;
        renderer.domElement.setAttribute('aria-hidden', 'true');
        host.appendChild(renderer.domElement);

        // Misma iluminación, colores y aristas que el Generador de Modelos.
        scene.add(new THREE.HemisphereLight(0xffffff, 0x84918a, 2));
        const keyLight = new THREE.DirectionalLight(0xffffff, 3.1);
        keyLight.position.set(-.7, 1.2, .9);
        keyLight.castShadow = true;
        keyLight.shadow.mapSize.set(2048, 2048);
        keyLight.shadow.bias = -.00008;
        keyLight.shadow.normalBias = .02;
        scene.add(keyLight);
        const fillLight = new THREE.DirectionalLight(0xd9e9ff, 1.45);
        fillLight.position.set(.8, .45, -1.1);
        scene.add(fillLight);
        const pmrem = new THREE.PMREMGenerator(renderer);
        const environment = new RoomEnvironment();
        const envTarget = pmrem.fromScene(environment, .04);
        scene.environment = envTarget.texture;
        environment.dispose();
        pmrem.dispose();

        const encoded = window.LEICH_GENERATOR_MODEL_CANAL;
        if (!encoded) throw new Error('Modelo integrado no disponible.');
        const binary = atob(encoded);
        const bytes = Uint8Array.from(binary, char => char.charCodeAt(0));
        const gltf = await new Promise((resolve, reject) => new GLTFLoader().parse(bytes.buffer, '', resolve, reject));
        const model = gltf.scene;
        const meshes = [];
        model.traverse(object => { if (object.isMesh) meshes.push(object); });
        const toLinear = value => value <= .04045 ? value / 12.92 : ((value + .055) / 1.055) ** 2.4;
        for (const mesh of meshes) {
            mesh.castShadow = true;
            mesh.receiveShadow = true;
            const colors = mesh.geometry.getAttribute('color');
            if (colors) {
                for (let i = 0; i < colors.count; i++) {
                    const rgb = [colors.getX(i), colors.getY(i), colors.getZ(i)];
                    const darkening = Math.max(...rgb) < .9 && Math.max(...rgb) - Math.min(...rgb) < .005 ? .42 : 1;
                    colors.setXYZ(i, ...rgb.map(value => toLinear(value) * darkening));
                }
                colors.needsUpdate = true;
            }
            const matte = source => {
                if (!source) return source;
                const glass = source.name?.toLowerCase().includes('cristal');
                return new THREE.MeshLambertMaterial({ name: source.name, color: source.color.clone(), map: source.map, alphaMap: source.alphaMap, opacity: glass ? .16 : source.opacity, transparent: glass || source.transparent, alphaTest: source.alphaTest, depthWrite: glass ? false : source.depthWrite, vertexColors: source.vertexColors, emissive: source.emissive?.clone(), side: THREE.DoubleSide });
            };
            mesh.material = Array.isArray(mesh.material) ? mesh.material.map(matte) : matte(mesh.material);
            const edges = new THREE.LineSegments(new THREE.EdgesGeometry(mesh.geometry, 24), new THREE.LineBasicMaterial({ color: 0x24313b, transparent: true, opacity: .88, depthWrite: false, toneMapped: false }));
            edges.renderOrder = 2;
            mesh.add(edges);
        }
        scene.add(model);
        model.updateMatrixWorld(true);

        const bounds = new THREE.Box3().setFromObject(model);
        const center = bounds.getCenter(new THREE.Vector3());
        const radius = Math.max(bounds.getSize(new THREE.Vector3()).length() / 2, .05);
        const gridSize = Math.max(radius * 9, .3);
        const grid = new THREE.GridHelper(gridSize, 24, 0x9caea1, 0xd5ded7);
        grid.material.transparent = true;
        grid.material.opacity = .54;
        scene.add(grid);

        const corners = [];
        for (const x of [bounds.min.x, bounds.max.x]) for (const y of [bounds.min.y, bounds.max.y]) for (const z of [bounds.min.z, bounds.max.z]) corners.push(new THREE.Vector3(x, y, z).sub(center));
        const front = new THREE.Vector3(0, 0, 1);
        const iso = new THREE.Vector3(1, 1, 1).normalize();
        const frontCamera = camera.clone();
        const isoCamera = camera.clone();
        frontCamera.position.copy(front);
        frontCamera.lookAt(0, 0, 0);
        isoCamera.position.copy(iso);
        isoCamera.lookAt(0, 0, 0);
        const orientation = new THREE.Quaternion();
        const right = new THREE.Vector3(), up = new THREE.Vector3(), direction = new THREE.Vector3();
        let aspect = 16 / 9, modelAreaFraction = 1;

        function draw(progress) {
            orientation.slerpQuaternions(frontCamera.quaternion, isoCamera.quaternion, progress);
            right.set(1, 0, 0).applyQuaternion(orientation);
            up.set(0, 1, 0).applyQuaternion(orientation);
            direction.set(0, 0, 1).applyQuaternion(orientation);
            const halfWidth = Math.max(...corners.map(point => Math.abs(point.dot(right))));
            const halfHeight = Math.max(...corners.map(point => Math.abs(point.dot(up))));
            const frameHeight = Math.max(halfHeight / modelAreaFraction, halfWidth / aspect) * 1.16;
            const verticalOffset = frameHeight * (1 - modelAreaFraction);
            camera.left = -frameHeight * aspect;
            camera.right = frameHeight * aspect;
            camera.top = frameHeight - verticalOffset;
            camera.bottom = -frameHeight - verticalOffset;
            camera.position.copy(center).addScaledVector(direction, radius * 5);
            camera.quaternion.copy(orientation);
            camera.far = radius * 20;
            camera.updateProjectionMatrix();

            // La cuadrícula gira con la transición alrededor del fondo del canal.
            const gridAngle = (1 - progress) * Math.PI / 2;
            grid.rotation.x = gridAngle;
            const gridOffset = gridSize * .002;
            const gridShift = (center.z - bounds.min.z) * progress;
            grid.position.set(center.x, bounds.min.y - Math.cos(gridAngle) * gridOffset - Math.sin(gridAngle) * gridShift, bounds.min.z - Math.sin(gridAngle) * gridOffset + Math.cos(gridAngle) * gridShift);
            renderer.render(scene, camera);
        }

        // Tiempo acumulado: cambiar el tema solo cambia el fondo CSS, nunca el reloj.
        const timing = { front: 3000, transition: 1400, iso: 3000 };
        const duration = timing.front + timing.transition * 2 + timing.iso;
        const ease = t => t * t * (3 - 2 * t);
        const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)');
        function progressAt(elapsed) {
            if (reducedMotion.matches) return 1;
            const phase = elapsed % duration;
            if (phase < timing.front) return 0;
            if (phase < timing.front + timing.transition) return ease((phase - timing.front) / timing.transition);
            if (phase < timing.front + timing.transition + timing.iso) return 1;
            return 1 - ease((phase - timing.front - timing.transition - timing.iso) / timing.transition);
        }

        let elapsed = 0, lastFrame = null, frameId = 0, isVisible = false;
        function tick(now) {
            if (lastFrame !== null) elapsed += Math.min(now - lastFrame, 100);
            lastFrame = now;
            draw(progressAt(elapsed));
            frameId = requestAnimationFrame(tick);
        }
        function updatePlayback() {
            const shouldPlay = isVisible && !document.hidden && !reducedMotion.matches;
            if (shouldPlay && !frameId) {
                lastFrame = null;
                frameId = requestAnimationFrame(tick);
            } else if (!shouldPlay && frameId) {
                cancelAnimationFrame(frameId);
                frameId = 0;
                lastFrame = null;
            }
            if (reducedMotion.matches) draw(1);
        }
        function resize() {
            const width = host.clientWidth, height = host.clientHeight;
            if (!width || !height) return;
            aspect = width / height;
            modelAreaFraction = THREE.MathUtils.clamp(1 - (intro?.offsetHeight || 0) / height, .25, 1);
            renderer.setSize(width, height, false);
            draw(progressAt(elapsed));
        }
        const resizeObserver = new ResizeObserver(resize);
        resizeObserver.observe(host);
        if (intro) resizeObserver.observe(intro);
        new IntersectionObserver(entries => {
            isVisible = entries.some(entry => entry.isIntersecting && entry.intersectionRatio > .1);
            updatePlayback();
        }, { threshold: [.1, .2] }).observe(host);
        document.addEventListener('visibilitychange', updatePlayback);
        reducedMotion.addEventListener('change', updatePlayback);
        resize();
        status.remove();
    }

    initialize().catch(error => {
        console.error('No se pudo iniciar la demostración del canal.', error);
        status.textContent = 'No se pudo cargar la demostración del canal.';
    });
})();
