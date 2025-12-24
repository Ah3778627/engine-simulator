"""Data store for physics engine concepts, focusing on game development physics.



This module contains comprehensive data about classical mechanics, numerical integration,

collision detection, and the challenges of real-time physics simulation in games.

"""



PHYSICS_FUNDAMENTALS = {

    "Newton's First Law": {

        "statement": "An object at rest stays at rest, and an object in motion stays in motion with the same speed and in the same direction unless acted upon by an unbalanced force.",

        "equation": "F_net = 0 → a = 0 (for constant velocity)",

        "game_context": "Objects maintain velocity until forces are applied (friction, thrust, etc.)",

        "complexity": "Requires proper force accumulation and zero-force handling"

    },

    "Newton's Second Law": {

        "statement": "Force equals mass times acceleration.",

        "equation": "F = ma, or a = F/m",

        "game_context": "How forces affect object movement (gravity, explosions, collisions)",

        "complexity": "Mass affects responsiveness - heavy objects are harder to accelerate"

    },

    "Newton's Third Law": {

        "statement": "For every action, there is an equal and opposite reaction.",

        "equation": "F_A→B = -F_B→A",

        "game_context": "Rocket propulsion, recoil, collision impulses",

        "complexity": "Must apply equal/opposite forces to interacting objects"

    }

}



INTEGRATION_METHODS = {

    "Euler Integration": {

        "description": "Simplest numerical integration - uses current derivatives to predict next state",

        "equations": ["v_{n+1} = v_n + a_n * dt", "x_{n+1} = x_n + v_n * dt"],

        "advantages": "Simple, fast, low memory usage",

        "disadvantages": "Unstable for large timesteps, energy not conserved, accumulates error",

        "game_usage": "Simple games, when performance > accuracy",

        "stability": "Conditionally stable (dt < 2/ω for oscillatory systems)"

    },

    "Verlet Integration": {

        "description": "Uses position-based integration, more stable than Euler",

        "equations": ["x_{n+1} = 2*x_n - x_{n-1} + a_n * dt²", "v_n = (x_{n+1} - x_{n-1}) / (2*dt)"],

        "advantages": "Symplectic (conserves energy), stable, time-reversible",

        "disadvantages": "Requires previous position, velocity derived (not stored)",

        "game_usage": "Molecular dynamics, cloth simulation, particle systems",

        "stability": "Unconditionally stable for many systems"

    },

    "Runge-Kutta 4th Order": {

        "description": "High-accuracy integration using multiple derivative evaluations",

        "equations": ["k1 = f(t_n, y_n)", "k2 = f(t_n + dt/2, y_n + k1*dt/2)", "k3 = f(t_n + dt/2, y_n + k2*dt/2)", "k4 = f(t_n + dt, y_n + k3*dt)", "y_{n+1} = y_n + (dt/6)*(k1 + 2*k2 + 2*k3 + k4)"],

        "advantages": "Very accurate, 4th-order convergence",

        "disadvantages": "Expensive (4 function evaluations per step), complex implementation",

        "game_usage": "High-precision simulations, spacecraft, when accuracy critical",

        "stability": "Conditionally stable but very accurate"

    },

    "Semi-Implicit Euler": {

        "description": "Updates velocity first, then position - more stable than explicit Euler",

        "equations": ["v_{n+1} = v_n + a_n * dt", "x_{n+1} = x_n + v_{n+1} * dt"],

        "advantages": "More stable than explicit Euler, dampens oscillations",

        "disadvantages": "Still accumulates error over time, not energy conserving",

        "game_usage": "Most game physics engines (Box2D, Bullet) use variations of this",

        "stability": "More stable than explicit Euler"

    }

}



GRAVITY_CONCEPTS = {

    "Universal Gravitation": {

        "law": "F = G * (m1 * m2) / r²",

        "parameters": "G = 6.67430 × 10^-11 m³ kg⁻¹ s⁻²",

        "game_simplification": "Often simplified to constant acceleration: a = -g * ŷ",

        "complexity": "N-body problems are O(n²), expensive for many objects"

    },

    "Gravitational Potential": {

        "equation": "U = -G * (m1 * m2) / r",

        "gradient": "F = -∇U (force is negative gradient of potential)",

        "game_usage": "Orbital mechanics, planetary systems",

        "optimization": "Use Barnes-Hut algorithm for N-body simulation"

    },

    "Effective Gravity": {

        "concept": "Gravity varies with altitude, rotation creates centrifugal force",

        "equation": "g_effective = g - ω²r (at equator)",

        "game_context": "Different gravity on different planets, artificial gravity in space stations",

        "complexity": "Non-uniform gravity fields require position-dependent calculations"

    }

}



COLLISION_DETECTION = {

    "Broad Phase": {

        "purpose": "Quickly eliminate objects that can't possibly collide",

        "methods": "Sweep and Prune, Bounding Volume Hierarchy (BVH), Spatial Hashing",

        "complexity": "O(n log n) to O(n²) in worst case",

        "game_impact": "Critical for performance - 1000+ objects need efficient culling"

    },

    "Narrow Phase": {

        "purpose": "Precise collision detection for potential collisions",

        "methods": "GJK algorithm, SAT (Separating Axis Theorem), Minkowski sums",

        "complexity": "Convex shapes: O(vertices), Complex meshes: O(triangles)",

        "game_impact": "Must be fast enough for real-time (sub-millisecond per frame)"

    },

    "Collision Response": {

        "impulse": "J = -(1 + e) * (v_rel · n) / (1/m1 + 1/m2 + (r1 × n)²/I1 + (r2 × n)²/I2)",

        "equations": "Complex impulse calculation with restitution, friction, angular momentum",

        "constraints": "Position correction to prevent sinking, warm starting for stability",

        "complexity": "Sequential impulses, constraint satisfaction, iterative solving"

    }

}



PENDULUM_PHYSICS = {

    "Simple Pendulum": {

        "equation": "d²θ/dt² + (g/L)sinθ = 0",

        "small_angle": "d²θ/dt² + (g/L)θ ≈ 0 (harmonic oscillator)",

        "period": "T = 2π√(L/g)",

        "game_complexity": "Nonlinear for large angles, requires numerical integration"

    },

    "Double Pendulum": {

        "equations": "Coupled nonlinear differential equations, chaotic behavior",

        "complexity": "Extremely sensitive to initial conditions, demonstrates chaos theory",

        "game_usage": "Complex swinging objects, chains, ropes",

        "numerical_challenge": "Requires stable integration, energy conservation"

    },

    "Damped Pendulum": {

        "equation": "d²θ/dt² + b*dθ/dt + (g/L)sinθ = 0",

        "damping": "Energy dissipation through friction/drag",

        "game_context": "Realistic swinging with air resistance, joint friction",

        "stability": "Damping helps prevent numerical instability"

    }

}



RIGID_BODY_DYNAMICS = {

    "Linear Momentum": {

        "equation": "p = m*v",

        "conservation": "Total momentum conserved in isolated systems",

        "game_context": "Object movement, collision impulses",

        "complexity": "Must track for all objects, apply conservation laws"

    },

    "Angular Momentum": {

        "equation": "L = I*ω (for rigid bodies)",

        "tensor": "I is 3x3 inertia tensor, depends on mass distribution",

        "game_context": "Spinning objects, torque from forces",

        "complexity": "Inertia tensor changes with rotation, requires matrix math"

    },

    "Torque": {

        "equation": "τ = r × F",

        "angular_acceleration": "α = τ / I",

        "game_context": "Rotational forces, levers, hinges",

        "complexity": "Cross products, coordinate system transformations"

    }

}



CONSTRAINTS_AND_JOINTS = {

    "Distance Constraint": {

        "equation": "C = |p2 - p1| - d = 0",

        "derivative": "Ċ = (v2 - v1) · n",

        "jacobian": "∇C = [-n, n] for positions",

        "usage": "Ropes, chains, fixed distances"

    },

    "Hinge Joint": {

        "constraints": "3 DOF constrained (2 angular + 1 distance)",

        "equations": "Complex system of constraint equations",

        "game_usage": "Doors, wheels, robotic arms",

        "complexity": "Multiple coupled constraints, stability issues"

    },

    "Contact Constraints": {

        "non_penetration": "C = (p2 - p1) · n ≥ 0",

        "friction": "Tangential forces limited by normal force",

        "baumgarte": "Position correction: Ċ = -β*C/dt (stabilization)",

        "complexity": "Inequality constraints, friction cones, warm starting"

    }

}



PHYSICS_ENGINE_CHALLENGES = {

    "Numerical Stability": {

        "issues": "Integration error accumulation, constraint drift, energy gain/loss",

        "solutions": "Adaptive timesteps, stabilization terms, energy correction",

        "game_impact": "Objects sinking through floors, exploding stacks, unrealistic behavior"

    },

    "Performance": {

        "bottlenecks": "Broad-phase culling, constraint solving, collision detection",

        "optimizations": "Spatial partitioning, parallel processing, simplified collision shapes",

        "game_impact": "Frame rate drops with many physics objects"

    },

    "Tuning": {

        "parameters": "Damping, restitution, friction, solver iterations",

        "difficulty": "No universal values, depends on scale and desired feel",

        "game_impact": "Physics feeling 'right' requires extensive testing and iteration"

    },

    "Scale": {

        "problems": "Different scales need different integration methods",

        "solutions": "Adaptive algorithms, multi-scale simulation",

        "game_impact": "Ragdolls work at human scale, orbital mechanics at astronomical scale"

    }

}



GAME_PHYSICS_SIMULATIONS = {

    "Projectile Motion": {

        "equations": ["x(t) = x0 + v0x*t", "y(t) = y0 + v0y*t - 0.5*g*t²"],

        "complexity": "Simple ballistic trajectory",

        "game_usage": "Bullets, grenades, thrown objects"

    },

    "Orbital Mechanics": {

        "equations": ["F = GMm/r²", "v = √(GM/r)", "T = 2π√(r³/GM)"],

        "complexity": "Kepler's laws, conic sections",

        "game_usage": "Space games, planetary systems"

    },

    "Rigid Body Stacks": {

        "challenge": "Preventing pyramid collapse, maintaining stability",

        "techniques": "Position correction, warm starting, iterative solving",

        "complexity": "Many interacting constraints, numerical drift"

    },

    "Cloth Simulation": {

        "method": "Mass-spring systems with distance constraints",

        "equations": "F = k*(L - L0) + damping",

        "complexity": "Many particles, stability issues, performance intensive"

    },

    "Soft Bodies": {

        "methods": "Finite element method, position-based dynamics",

        "complexity": "Nonlinear materials, deformation, contact handling",

        "game_usage": "Jelly objects, deformable terrain"

    }

}



CALCULUS_IN_PHYSICS = {

    "Differential Equations": {

        "types": "ODEs (ordinary), PDEs (partial), SDEs (stochastic)",

        "physics_examples": "Newton's laws (ODE), Heat equation (PDE), Brownian motion (SDE)",

        "numerical_methods": "Runge-Kutta, finite differences, Monte Carlo",

        "complexity": "Analytical solutions rare, numerical methods required"

    },

    "Vector Calculus": {

        "operators": "Gradient ∇, Divergence ∇·, Curl ∇×, Laplacian ∇²",

        "physics_usage": "Force fields, fluid dynamics, electromagnetism",

        "game_context": "Gravity fields, magnetic forces, fluid simulation",

        "complexity": "3D vector operations, coordinate transformations"

    },

    "Optimization": {

        "methods": "Gradient descent, Newton's method, constrained optimization",

        "physics_usage": "Energy minimization, trajectory optimization",

        "game_context": "AI pathfinding, physics-based animation",

        "complexity": "Non-convex problems, local minima, computational cost"

    }

}

