/**
 * Draws a mesh that was built when the site was published
 * (`cadbuildr artifact build`). No Python and no kernel call: the mesh is a
 * file of the site, in the shape kernel-api answers.
 */
import { Bounds, OrbitControls } from "@react-three/drei";
import { Canvas } from "@react-three/fiber";
import { MeshGroup, type SerializedMeshPayload } from "@cadbuildr/sdk-react";
import React from "react";

// Foundation models are Z up, in millimetres; the scene is Y up.
const Z_UP_TO_Y_UP: [number, number, number] = [-Math.PI / 2, 0, 0];

export function BuiltViewer(props: {
  meshPayload: SerializedMeshPayload;
  background: string;
  cameraPosition: [number, number, number];
}): React.ReactElement {
  return (
    <Canvas camera={{ position: props.cameraPosition, fov: 45, near: 1, far: 20000 }}>
      <color attach="background" args={[props.background]} />
      <ambientLight intensity={0.85} />
      <hemisphereLight intensity={0.32} color="#f4e8dc" groundColor="#2a2110" />
      <directionalLight intensity={1.05} position={[20, 40, 25]} color="#fff5eb" />
      <Bounds fit observe margin={1.15}>
        <MeshGroup meshPayload={props.meshPayload} position={[0, 0, 0]} rotation={Z_UP_TO_Y_UP} />
      </Bounds>
      <OrbitControls makeDefault />
    </Canvas>
  );
}
