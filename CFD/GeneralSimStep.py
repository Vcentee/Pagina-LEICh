MeshSelection = 7 # Defines the geometry of the problem
    # 1: Von Karman 2D
    # 2: Canal PUCV 2D (No habilitado)
    # 3: Rectangular 2D (No habilitado)
    # 4: Lid driven cavity
    # 5: Back-facing Step 2D
    # 6: Back-facing Step 2D + Obstacle
    # 7: Rectangular Section Channel 1D
    # 8: Rectangular Section Channel 2D

GovEq = 4 # Depending on GovEq value you'll solve one of the following equations
    # if MeshSelection = 1, 2, 3, 4, 5 or 6:
        # 1: Steady Single phase Incompressible Navier Stokes Equations (u P2, p P1)
        # 2: Unsteady Single phase Incompressible Navier Stokes Equations (u P2, p P1)
        # 3: Steady Single phase Incompressible Navier Stokes Equations (u P1,p P1)
        # 4: Unsteady Single phase Incompressible Navier Stokes Equations (u P1, p P1)
    # if MeshSelection = 7:
        # 1: Steady Water Surface Profile Equations + Triangular Obstacle (h P1)
        # 2: Unsteady Saint Venant Equations + Triangular Obstacle (u P1, h P1)
        # 3: Unsteady Saint Venant Equations + Triangular Obstacle (u P2, h P1)
        # 4: Steady Water Surface Profile Equations + Triangular Obstacle (h P2)
        # 5: Unsteady Saint Venant Equations + Triangular Obstacle (u P1, h P2)
        # 6: Unsteady Saint Venant Equations + Triangular Obstacle (u P2, h P2)
    # If MeshSelection = 8
        # 1: Steady Saint Venant Equations + Triangular Obstacle (u P1, h P1)
        # 2: Unsteady Saint Venant Equations + Triangular Obstacle (u P1, h P2)
        # 3: Steady Saint Venant Equations + Triangular Obstacle (u P2, h P1)
        # 4: Unsteady Saint Venant Equations + Triangular Obstacle (u P2, h P2)

InitialCondition = 2
    # if MeshSelection = 1, 2, 3, 4, 5 or 6:
        # 1: Quiescent initial condition
            # For Navier Stokes equations adjusts the initial conditions as 0
        # 2: Linear Steady initial condition
            # For Navier Stokes equations resolves an initial system without convection and temporal terms
            # For Water Surface equation does nothing
            # For Saint Venant equations resolves an initial system without non-linear terms and temporal temrs

StabilizationMethod = 0
        # 0: No Stabilization
    # For Navier Stokes problem
        # 1: Brezzi-Pitkäranta pressure gradient (BP)
        # 2: Streamline upwind Petrov Galerkin (SUPG)
        # 3: BP + SUPG
    # For Water Surface Profile problem
        # 1: Critical Regime (CR)
        # 2: Streamline upwind Petrov Galerkin (SUPG)
        # 3: CR + SUPG
    # For Saint Venant problem
        # 1: Entropy Viscosity (EV)
        # 2: Streamline upwind Petrov Galerkin (SUPG)
        # 3: CR + SUPG

EqParameters = [[0.06, 0.068], 0.36, 0.01356] # Depending on GovEq the parameters will be the following
    # if MeshSelection = 1, 2, 3, 4, 5 or 6:
        # if GovEq = 1, 2, 3 or 4: [dynamic viscosity [Pa*s], fluid density [kg/m^3]]
    # if MeshSelection = 7:
        # if GovEq = 1, 2: [Manning Coeficients [s/m^(1/3)], Channel Width [m], Flow Rate [m^3/s]]

InletCondition = [1, [0.18, None]]
    # For Navier Stokes problem
        # [1, Re]: Use Re to give a máx inlet velocity
        # [2, max_intlet_u]: Use u to give a máx inlet velocity
    # For Water Surface Profile problem #! If one is unknown use None
        # [1, [h_in, h_out]]: Use h_in to give an inlet water depth and h_out to give an outlet water depth
    # For Saint Venant problem #! If one is unknown use None
        # [1, [h_in, h_out]: Use h_in to give an inlet water depth and h_out to give an outlet water depth
        # [2, [u_in, u_out]: Use u_in to give an inlet velocity and u_out to give an outlet velocity
        # [3, [h_in, u_out]: Use h_in to give an inlet water depth and u_out to give an outlet velocity
        # [4, [u_in, h_out]: Use u_in to give an inlet velocity and h_out to give an outlet water depth

NonLinearSolver = 1 # Depending on NonLinearSolver value you'll solve non lineal terms in one of the following methods
    # 1: Newton
    # 2: Picard
    # 3: Picard + AA

beta = 1 # Relaxation parameter for Picard + AA, #! Only works on Picard + AA non lineal solver
m = 5 # Memory parameter for Picard + AA, #! Only works on Picard + AA non lineal solver

MinSquareProblem = 2 #! Only works on Picard + AA non lineal solver
    # 1: Lagrange Multipliers (l2)
    # 2: a_0 = 1 - sum(a^hat) + QR (l2)
    # 3: a_0 = 1 - sum(a^hat) + QR (H1 or L2)

QRSwitch = 0 #! Only works on Picard + AA non lineal solver
    # 0: Don't use a QR factorization on the min square problem
    # 1: Use a QR factorization on the min square problem

StiffnessMatrixSwitch = 0 #! Only works on Picard + AA non lineal solver
    # 0: Don't use the stiffness matrix on the min square problem (L2)
    # 1: Use the stiffness matrix on the min square problem (H1)

NormForPicard = 1 #! Only works on Picard + AA non lineal solver
    # 0: Use l2 norm for Picard
    # 1: Use L2 norm for Picard
    # 2: Use H1 norm for Picard

max_k = 2000 # Max iterations, #! Only works on Picard or Picard + AA non lineal solver
tol = 1e-5 # norm tolerance, #! Only works on Picard or Picard + AA non lineal solver
stagnation_window = 20 # Last stagnation iterations, #! Only works on Picard or Picard + AA non lineal solver
stagnation_tol = 1e-6 # Stagnation tolerance for e_abs, #! Only works on Picard or Picard + AA non lineal solver
oscillation_window = 100 # Last oscillation iterations, #! Only works on Picard or Picard + AA non lineal solver
oscillation_tol = 1e-4 # oscillation tolerance for a_rel, #! Only works on Picard or Picard + AA non lineal solver

dt = 0.01 # Time step
T = 20 # Total time

CodeProtocol = 2
    # 1: Simulation
    # 2: Simulation + Animation
    # 3: Animation only
    # 4: Batch animation

# There are no variables to modify after this line

from firedrake import *
from pathlib import Path
from firedrake.output import VTKFile
from petsc4py import PETSc
import os
import numpy as np
import subprocess

base_dir = os.path.dirname(os.path.abspath(__file__))
MeshOptions = {1: ("VonKarman2D.msh", "Von Karman 2D"),
               2: ("PUCV2D.msh", "PUCV 2D"),
               3: ("Rectangular2D.msh", "Rectangular 2D"),
               4: ("LidDrivenCavity2D.msh", "Lid Driven Cavity 2D"),
               5: ("BackwardfacingStep2D.msh", "BackwardFacing Step 2D"),
               6: ("BackwardfacingStep2DCO.msh", "BackwardFacing Step 2D + Obstacle"),
               7: ("RectangularChannel1D.msh", "Rectangular Channel 1D"),
               8: ("RectangularChannel2D.msh", "Rectangular Channel 2D")}

mesh_name, mesh_folder = MeshOptions[MeshSelection]

mesh_paths = [os.path.join(base_dir, mesh_name), os.path.join(base_dir, mesh_folder, mesh_name),]

mesh_path = next((path for path in mesh_paths if os.path.isfile(path)), None)

mesh = Mesh(mesh_path)

def FunctionSpaces(mesh, MeshSelection, GovEq, NonLinearSolver):
    if NonLinearSolver not in (1, 2, 3):
        raise ValueError(f"NonLinearSolver = {NonLinearSolver} no es válido.")

    Spaces = {"V": None, "Q": None, "H": None, "W": None}
    Coordinates = {"x": None, "y": None}
    Fields = {"current": {"u": None, "p": None, "h": None}, "time": {"u": None, "p": None, "h": None}, "picard": {"u": None, "p": None, "h": None}, "initial": {"u": None, "p": None, "h": None}}
    Tests = {"velocity": None, "pressure": None, "depth": None}
    Trials = {"velocity": None, "pressure": None, "depth": None}
    Auxiliary = {"w": None, "w_t": None, "w_k": None, "w_0": None}

    if MeshSelection in (1, 2, 3, 4, 5, 6):
        x, y = SpatialCoordinate(mesh)
        Coordinates.update({"x": x, "y": y})

        if MeshSelection not in (1, 3, 4, 5, 6):
            raise ValueError(f"MeshSelection = {MeshSelection} no tiene una construcción de espacios implementada.")

        if GovEq in (3, 4):
            V_space = VectorFunctionSpace(mesh, "CG", 1)
            Q_space = FunctionSpace(mesh, "CG", 1)
        elif GovEq in (1, 2):
            V_space = VectorFunctionSpace(mesh, "CG", 2)
            Q_space = FunctionSpace(mesh, "CG", 1)
        else:
            raise ValueError(f"GovEq = {GovEq} no es válido para Navier Stokes.")

        W_space = V_space * Q_space

        w = Function(W_space)
        w_t = Function(W_space)
        w_0 = Function(W_space)

        u, p = split(w)
        u_t, p_t = split(w_t)
        u_0, p_0 = split(w_0)

        if NonLinearSolver in (2, 3):
            w_k = Function(W_space)
            u_k, p_k = split(w_k)
        else:
            w_k = None
            u_k = p_k = None

        v, q = TestFunctions(W_space)
        v_t, q_t = TrialFunctions(W_space)

        Spaces.update({"V": V_space, "Q": Q_space, "W": W_space})
        Fields["current"].update({"u": u, "p": p})
        Fields["time"].update({"u": u_t, "p": p_t})
        Fields["picard"].update({"u": u_k, "p": p_k})
        Fields["initial"].update({"u": u_0, "p": p_0})
        Tests.update({"velocity": v, "pressure": q})
        Trials.update({"velocity": v_t, "pressure": q_t})
        Auxiliary.update({"w": w, "w_t": w_t, "w_k": w_k, "w_0": w_0})

    elif MeshSelection == 7:
        Coordinates["x"] = SpatialCoordinate(mesh)[0]

        if GovEq in (1, 4):
            if GovEq == 1:
                H_space = FunctionSpace(mesh, "CG", 1)

            elif GovEq == 4:
                H_space = FunctionSpace(mesh, "CG", 2)

            h = Function(H_space)
            h_t = Function(H_space)
            h_0 = Function(H_space)

            if NonLinearSolver in (2, 3):
                h_k = Function(H_space)

            else:
                h_k = None

            v = TestFunction(H_space)
            v_t = TrialFunction(H_space)

            Spaces.update({"H": H_space, "W": H_space})
            Fields["current"]["h"] = h
            Fields["time"]["h"] = h_t
            Fields["picard"]["h"] = h_k
            Fields["initial"]["h"] = h_0
            Tests["depth"] = v
            Trials["depth"] = v_t

            Auxiliary.update({"w": h, "w_t": h_t, "w_k": h_k, "w_0": h_0})

        elif GovEq in (2, 3, 5, 6):
            if GovEq in (2, 5):
                V_space = FunctionSpace(mesh, "CG", 1)

            elif GovEq in (3, 6):
                V_space = FunctionSpace(mesh, "CG", 2)

            if GovEq in (2, 3):
                H_space = FunctionSpace(mesh, "CG", 1)

            elif GovEq in (5, 6):
                H_space = FunctionSpace(mesh, "CG", 2)

            W_space = V_space * H_space

            w = Function(W_space)
            w_t = Function(W_space)
            w_0 = Function(W_space)

            u, h = split(w)
            u_t, h_t = split(w_t)
            u_0, h_0 = split(w_0)

            if NonLinearSolver in (2, 3):
                w_k = Function(W_space)
                u_k, h_k = split(w_k)

            else:
                w_k = None
                h_k = u_k = None

            v, q = TestFunctions(W_space)
            v_t, q_t = TrialFunctions(W_space)

            Spaces.update({"V": V_space, "H": H_space, "W": W_space})
            Fields["current"].update({"h": h, "u": u})
            Fields["time"].update({"h": h_t, "u": u_t})
            Fields["picard"].update({"h": h_k, "u": u_k})
            Fields["initial"].update({"h": h_0, "u": u_0})
            Tests.update({"depth": q, "velocity": v})
            Trials.update({"depth": q_t, "velocity": v_t})
            Auxiliary.update({"w": w, "w_t": w_t, "w_k": w_k, "w_0": w_0})

        else:
            raise ValueError(f"GovEq = {GovEq} no es válido para MeshSelection = 7.")

    else:
        raise ValueError(f"MeshSelection = {MeshSelection} no tiene una construcción implementada.")

    return Spaces, Coordinates, Fields, Tests, Trials, Auxiliary

Spaces, Coordinates, Fields, Tests, Trials, Auxiliary = FunctionSpaces(mesh, MeshSelection, GovEq, NonLinearSolver)

dt = Constant(dt)

def BorderConditions(MeshSelection, GovEq, EqParameters, InletCondition, Spaces, Coordinates):
    bcs = []
    nullspace = None
    Re = None
    Max_inlet_u = None

    W_space = Spaces["W"]
    x = Coordinates["x"]
    y = Coordinates["y"]

    if MeshSelection == 1:  # Von Karman 2D
        if InletCondition[0] == 1:
            Max_inlet_u = 3/2 * InletCondition[1] * EqParameters[0] / (2 * EqParameters[1] * 0.1)
        elif InletCondition[0] == 2:
            Max_inlet_u = InletCondition[1]
        else:
            raise ValueError(f"InletCondition = {InletCondition[0]} no es válido.")

        bcs.append(DirichletBC(W_space.sub(0), as_vector((4 * Max_inlet_u * y * (0.41 - y) / (0.41**2), 0.0)), 2))
        bcs.append(DirichletBC(W_space.sub(0), Constant((0.0, 0.0)), 4))
        bcs.append(DirichletBC(W_space.sub(0), Constant((0.0, 0.0)), 5))
        bcs.append(DirichletBC(W_space.sub(1), Constant(0.0), 3))

        if InletCondition[0] == 1:
            Re = InletCondition[1]
        elif InletCondition[0] == 2:
            Re = 2/3 * Max_inlet_u * 0.1 * EqParameters[1] / EqParameters[0]

    elif MeshSelection == 4:  # Lid Driven Cavity 2D
        if InletCondition[0] == 1:
            Max_inlet_u = 3/2 * InletCondition[1] * EqParameters[0] / (EqParameters[1] * 1)
        elif InletCondition[0] == 2:
            Max_inlet_u = InletCondition[1]
        else:
            raise ValueError(f"InletCondition = {InletCondition[0]} no es válido.")

        x1 = 0.1
        u1 = conditional(x <= x1, 0.5 * (1 - cos(pi * x / x1)), conditional(x < 1 - x1, 1, 0.5 * (1 - cos(pi * (1 - x) / x1))))
        u1 = u1 * Max_inlet_u
        u_lid = as_vector((u1, 0.0))

        bcs.append(DirichletBC(W_space.sub(0), Constant((0.0, 0.0)), 2))
        bcs.append(DirichletBC(W_space.sub(0), Constant((0.0, 0.0)), 3))
        bcs.append(DirichletBC(W_space.sub(0), Constant((0.0, 0.0)), 5))
        bcs.append(DirichletBC(W_space.sub(0), u_lid, 4))

        nullspace = MixedVectorSpaceBasis(W_space, [W_space.sub(0), VectorSpaceBasis(constant=True)])

        if InletCondition[0] == 1:
            Re = InletCondition[1]
        elif InletCondition[0] == 2:
            Re = 2/3 * Max_inlet_u * EqParameters[1] / EqParameters[0]

    elif MeshSelection in (5, 6):  # Backward Facing Step 2D
        if InletCondition[0] == 1:
            Max_inlet_u = 3/2 * InletCondition[1] * EqParameters[0] / EqParameters[1]
        elif InletCondition[0] == 2:
            Max_inlet_u = InletCondition[1]
        else:
            raise ValueError(f"InletCondition = {InletCondition[0]} no es válido.")

        bcs.append(DirichletBC(W_space.sub(0), as_vector((4 * Max_inlet_u * y * (1 - y), 0.0)), 2))
        bcs.append(DirichletBC(W_space.sub(0), Constant((0.0, 0.0)), 4))
        bcs.append(DirichletBC(W_space.sub(1), Constant(0.0), 3))

        if InletCondition[0] == 1:
            Re = InletCondition[1]
        elif InletCondition[0] == 2:
            Re = 2/3 * Max_inlet_u * EqParameters[1] / EqParameters[0]

    elif MeshSelection == 7:  # Rectangular Channel 1D
        if GovEq in (1, 4):  # Water Surface Profile (EH)
            condition, values = InletCondition

            if condition != 1:
                raise ValueError("For the Water Surface Profile problem, InletCondition must use selector 1.")

            if len(values) != 2:
                raise ValueError("InletCondition must have the format [1, [h_in, h_out]].")

            h_in, h_out = values

            B = EqParameters[1]
            Q = EqParameters[2]
            g = 9.81
            critical_tol = 1e-6

            if B <= 0 or Q <= 0:
                raise ValueError("Channel width and discharge must be positive.")

            if h_in is not None and h_in <= 0:
                raise ValueError("The inlet water depth must be positive.")

            if h_out is not None and h_out <= 0:
                raise ValueError("The outlet water depth must be positive.")

            bcs = []

            if h_in is not None and h_out is None:
                bcs.append(DirichletBC(W_space, Constant(h_in), 2))

            elif h_in is None and h_out is not None:
                bcs.append(DirichletBC(W_space, Constant(h_out), 3))

            else:
                Fr_in = Q / (B * sqrt(g * h_in**3))
                Fr_out = Q / (B * sqrt(g * h_out**3))

                inlet_critical = abs(Fr_in - 1.0) < critical_tol
                outlet_critical = abs(Fr_out - 1.0) < critical_tol

                if inlet_critical or outlet_critical:
                    if inlet_critical:
                        bcs.append(DirichletBC(W_space, Constant(h_in), 2))

                    if outlet_critical:
                        bcs.append(DirichletBC(W_space, Constant(h_out), 3))

                elif Fr_in < 1.0 and Fr_out < 1.0:
                    bcs.append(DirichletBC(W_space, Constant(h_out), 3))

                elif Fr_in > 1.0 and Fr_out > 1.0:
                    bcs.append(DirichletBC(W_space, Constant(h_in), 2))

                elif Fr_in < 1.0 and Fr_out > 1.0:
                    bcs.append(DirichletBC(W_space, Constant(h_in), 2))
                    bcs.append(DirichletBC(W_space, Constant(h_out), 3))

                else:
                    bcs.append(DirichletBC(W_space, Constant(h_in), 2))
                    bcs.append(DirichletBC(W_space, Constant(h_out), 3))

        elif GovEq in (2, 3, 5, 6):  # Saint-Venant 1D
            B, Q = EqParameters[1], EqParameters[2]
            condition, values = InletCondition

            if condition not in (1, 2, 3, 4):
                raise ValueError(f"InletCondition = {condition} no es válido para Saint-Venant.")

            if len(values) != 2:
                raise ValueError("Saint-Venant requiere dos posiciones: [valor_in, valor_out], permitiendo None.")

            if B <= 0 or Q <= 0:
                raise ValueError("Esta implementación supone B > 0 y Q > 0 (flujo de izquierda a derecha).")

            g = 9.81
            critical_tol = 1e-6

            if condition == 1:
                h_in, h_out = values
                inlet_variable, outlet_variable = "h", "h"

            elif condition == 2:
                u_in, u_out = values
                inlet_variable, outlet_variable = "u", "u"

            elif condition == 3:
                h_in, u_out = values
                inlet_variable, outlet_variable = "h", "u"

            else:
                u_in, h_out = values
                inlet_variable, outlet_variable = "u", "h"

            inlet_value = values[0]
            outlet_value = values[1]

            state = lambda value, variable: (value, Q/(B*value)) if variable == "h" else (Q/(B*value), value)

            if inlet_value is not None:
                h_in, u_in = state(inlet_value, inlet_variable)

                if h_in <= 0 or u_in <= 0:
                    raise ValueError("La altura y velocidad de entrada deben ser positivas.")

                Fr_in = u_in / sqrt(g*h_in)

                if abs(Fr_in - 1.0) < critical_tol:
                    raise ValueError("La entrada está prácticamente en régimen crítico. Se requiere definir explícitamente el tratamiento de frontera.")

                if Fr_in < 1.0:
                    if inlet_variable == "h":
                        bcs.append(DirichletBC(W_space.sub(1), Constant(h_in), 2))

                    else:
                        bcs.append(DirichletBC(W_space.sub(0), Constant(u_in), 2))

                else:
                    bcs.append(DirichletBC(W_space.sub(0), Constant(u_in), 2))
                    bcs.append(DirichletBC(W_space.sub(1), Constant(h_in), 2))

            if outlet_value is not None:
                h_out, u_out = state(outlet_value, outlet_variable)

                if h_out <= 0 or u_out <= 0:
                    raise ValueError("La altura y velocidad de salida deben ser positivas.")

                Fr_out = u_out / sqrt(g*h_out)

                if abs(Fr_out - 1.0) < critical_tol:
                    raise ValueError("La salida está prácticamente en régimen crítico. Se requiere definir explícitamente el tratamiento de frontera.")

                if Fr_out < 1.0:
                    if outlet_variable == "h":
                        bcs.append(DirichletBC(W_space.sub(1), Constant(h_out), 3))

                    else:
                        bcs.append(DirichletBC(W_space.sub(0), Constant(u_out), 3))

    else:
        raise ValueError(f"MeshSelection = {MeshSelection} no tiene condiciones de borde implementadas.")

    return bcs, nullspace, Re, Max_inlet_u

bcs, nullspace, Re, Max_inlet_u = BorderConditions(MeshSelection, GovEq, EqParameters, InletCondition, Spaces, Coordinates)

def VariationalForm(MeshSelection, mesh, GovEq, NonLinearSolver, StabilizationMethod, dt, Fields, Tests, EqParameters):
    h_mesh = Constant(max(mesh.cell_sizes.dat.data_ro))

    u, p, h = Fields["current"]["u"], Fields["current"]["p"], Fields["current"]["h"]
    u_t, p_t, h_t = Fields["time"]["u"], Fields["time"]["p"], Fields["time"]["h"]
    u_k, p_k, h_k = Fields["picard"]["u"], Fields["picard"]["p"], Fields["picard"]["h"]
    u_0, p_0, h_0 = Fields["initial"]["u"], Fields["initial"]["p"], Fields["initial"]["h"]

    if MeshSelection in (1, 3, 4, 5, 6):
        v, q = Tests["velocity"], Tests["pressure"]
        mu, rho = EqParameters

        # Temporal
        if GovEq in (2, 4):
            Temporal = (1/dt) * inner(u - u_t, v) * dx
        elif GovEq in (1, 3):
            Temporal = 0
        else:
            raise ValueError(f"GovEq = {GovEq} no es válido para Navier Stokes.")

        # Convection
        if NonLinearSolver == 1:
            Convection = inner(dot(u, nabla_grad(u)), v) * dx
        elif NonLinearSolver in (2, 3):
            Convection = inner(dot(u_k, nabla_grad(u)), v) * dx

        # Stabilization
        if GovEq in (1, 2):
            Stabilization = 0

        elif GovEq in (3, 4):

            Stabilization = 0

            if StabilizationMethod in (1, 3):
                Stabilization += -h_mesh**2 * inner(grad(p), grad(q)) * dx

            if StabilizationMethod in (2, 3):
                if NonLinearSolver == 1:
                    Stabilization += h_mesh**2 * inner(dot(u, nabla_grad(v)), dot(u, nabla_grad(u))) * dx
                elif NonLinearSolver in (2, 3):
                    Stabilization += h_mesh**2 * inner(dot(u_k, nabla_grad(v)), dot(u_k, nabla_grad(u))) * dx

        # Viscous
        Viscous = (mu/rho) * inner(grad(u), grad(v)) * dx
        Viscous_0 = (mu/rho) * inner(grad(u_0), grad(v)) * dx

        # Pressure
        Pressure = -(1/rho) * div(v) * p * dx
        Pressure_0 = -(1/rho) * div(v) * p_0 * dx

        # Continuity
        Continuity = -q * div(u) * dx
        Continuity_0 = -q * div(u_0) * dx

        a = Temporal + Convection + Viscous + Pressure + Stabilization + Continuity
        L = 0

        a_0 = Viscous_0 + Pressure_0 + Continuity_0
        L_0 = 0

    elif MeshSelection == 7:
        x = SpatialCoordinate(mesh)[0]
        dx_1D = dx(domain=mesh)

        B = EqParameters[1]
        Q = EqParameters[2]
        g = 9.81

        n = conditional(And(x >= 0.1, x < 0.48), EqParameters[0][1], EqParameters[0][0])

        S0 = conditional(x < 0.1, 0.04, conditional(x < 0.2, -0.96, conditional(x < 0.48, 0.04 + 0.1/0.28, 0.04)))

        eps_Fr = Constant(1e-5)

        if GovEq in (1, 4):
            # Water Surface Profile
            v = Tests["depth"]

            if StabilizationMethod not in (0, 1, 2, 3):
                raise ValueError(f"StabilizationMethod = {StabilizationMethod} no es válido para Water Surface Profile.")

            h_c = ((Q/B)**2/g)**(1/3)

            # Hydraulic properties
            if StabilizationMethod == 0:
                A = B*h
                P = B + 2*h
                Rh = A/P
                Fr2 = Q**2/(B**2*g*h**3)

                A_0 = B*h_0
                P_0 = B + 2*h_0
                Rh_0 = A_0/P_0
                Fr2_0 = Q**2/(B**2*g*h_0**3)

            elif StabilizationMethod in (1, 3):
                Fr2_raw = Q**2/(B**2*g*h**3)
                D_Fr = 1 - Fr2_raw
                w_Fr = conditional(D_Fr**2 < eps_Fr**2, (1 - D_Fr**2/eps_Fr**2)**2, 0.0)

                A = B*((1 - w_Fr)*h + w_Fr*h_c)
                P = B + 2*((1 - w_Fr)*h + w_Fr*h_c)
                Rh = A/P
                Fr2 = Q**2/(B**2*g*((1 - w_Fr)*h + w_Fr*h_c)**3)

                Fr2_raw_0 = Q**2/(B**2*g*h_0**3)
                D_Fr_0 = 1 - Fr2_raw_0
                w_Fr_0 = conditional(D_Fr_0**2 < eps_Fr**2, (1 - D_Fr_0**2/eps_Fr**2)**2, 0.0)

                A_0 = B*((1 - w_Fr_0)*h_0 + w_Fr_0*h_c)
                P_0 = B + 2*((1 - w_Fr_0)*h_0 + w_Fr_0*h_c)
                Rh_0 = A_0/P_0
                Fr2_0 = Q**2/(B**2*g*((1 - w_Fr_0)*h_0 + w_Fr_0*h_c)**3)

            Sf = n**2*Q**2/(A**2*Rh**(4/3))
            Sf_0 = n**2*Q**2/(A_0**2*Rh_0**(4/3))

            # Variational formulation
            a = (1 - Fr2)*h.dx(0)*v*dx_1D
            L = (S0 - Sf)*v*dx_1D

            # Stabilization
            Stabilization = 0

            if StabilizationMethod in (2, 3):
                # Strong residual
                Residual = (1 - Fr2)*h.dx(0) - (S0 - Sf)

                # SUPG parameter
                tau = h_mesh/(2*abs(1 - Fr2) + Constant(1e-6))

                Stabilization += tau*(1 - Fr2)*v.dx(0)*Residual*dx_1D

            a += Stabilization

            a_0 = (1 - Fr2_0)*h_0.dx(0)*v*dx_1D
            L_0 = (S0 - Sf_0)*v*dx_1D

        elif GovEq in (2, 3, 5, 6):
            # Saint-Venant

            if StabilizationMethod not in (0, 1, 2, 3):
                raise ValueError(f"StabilizationMethod = {StabilizationMethod} no es válido para Saint-Venant.")

            v, q = Tests["velocity"], Tests["depth"]

            A = B*h
            P = B + 2*h
            Rh = A/P

            Sf = n**2*u*abs(u)/Rh**(4/3)

            # Boundary fluxes
            n_x = FacetNormal(mesh)[0]

            # Conservative fluxes
            Flux_h = h*u
            Flux_q = h*u**2 + 0.5*g*h**2

            # Temporal
            Temporal_h = ((h - h_t)/dt)*q*dx_1D
            Temporal_q = ((h*u - h_t*u_t)/dt)*v*dx_1D

            # Convection
            Convection_h = -Flux_h*q.dx(0)*dx_1D
            Convection_q = -Flux_q*v.dx(0)*dx_1D

            # Boundary fluxes
            n_x = FacetNormal(mesh)[0]

            Boundary_h = Flux_h*q*n_x*(ds(2) + ds(3))
            Boundary_q = Flux_q*v*n_x*(ds(2) + ds(3))

            # Stabilization
            Stabilization = 0

            # Entropy viscosity: shock capturing
            if StabilizationMethod in (1, 3):

                # Mathematical entropy and entropy flux
                Eta = 0.5*h*u**2 + 0.5*g*h**2
                Eta_t = 0.5*h_t*u_t**2 + 0.5*g*h_t**2
                Psi = u*(0.5*h*u**2 + g*h**2)

                # Strong entropy residual
                Residual_eta = (Eta - Eta_t)/dt + Psi.dx(0) - u*g*h*(S0 - Sf)

                # Entropy viscosity coefficients
                C_E = 1.0
                C_max = 0.5
                eps_eta = Constant(1e-12)

                nu_EV_raw = C_E*h_mesh**2*abs(Residual_eta)/(abs(Eta) + eps_eta)
                nu_EV_max = C_max*h_mesh*(abs(u) + sqrt(g*h))
                nu_EV = conditional(nu_EV_raw < nu_EV_max, nu_EV_raw, nu_EV_max)

                # Conservative artificial diffusion
                Stabilization += nu_EV*(h.dx(0)*q.dx(0) + (h*u).dx(0)*v.dx(0))*dx_1D

            # SUPG
            if StabilizationMethod in (2, 3):

                # Strong residuals
                Residual_h = (h - h_t)/dt + Flux_h.dx(0)
                Residual_q = (h*u - h_t*u_t)/dt + Flux_q.dx(0) - g*h*(S0 - Sf)

                # Characteristic wave speed
                c = sqrt(g*h)

                # SUPG parameter
                tau = 1/sqrt((2/dt)**2 + (2*(abs(u) + c)/h_mesh)**2)

                # Transposed flux Jacobian acting on test-function gradients
                A_T_grad_v_h = (g*h - u**2)*v.dx(0)
                A_T_grad_v_q = q.dx(0) + 2*u*v.dx(0)

                Stabilization += tau*(A_T_grad_v_h*Residual_h + A_T_grad_v_q*Residual_q)*dx_1D

            a = Temporal_h + Convection_h + Temporal_q + Convection_q + Boundary_h + Boundary_q + Stabilization
            L = g*h*(S0 - Sf)*v*dx_1D

            # Initial condition
            A_0 = B*h_0
            P_0 = B + 2*h_0
            Rh_0 = A_0/P_0

            Sf_0 = n**2*u_0*abs(u_0)/Rh_0**(4/3)

            Flux_h_0 = h_0*u_0
            Flux_q_0 = h_0*u_0**2 + 0.5*g*h_0**2

            a_0 = -Flux_h_0*q.dx(0)*dx_1D - Flux_q_0*v.dx(0)*dx_1D
            L_0 = g*h_0*(S0 - Sf_0)*v*dx_1D

        else:
            raise ValueError(f"GovEq = {GovEq} no es válido para MeshSelection = 7.")

    else:
        raise ValueError(f"MeshSelection = {MeshSelection} no tiene una formulación variacional implementada.")

    F = a - L
    F_0 = a_0 - L_0

    return F, F_0, a, L, a_0, L_0, h_mesh

def EquationSolver(NonLinearSolver, max_k, tol, m, beta, F, a, L, bcs, Spaces, Tests, Trials, Auxiliary, NewtonSolverParameters, LinearSolverParameters, nullspace, LogPrint, stagnation_window, stagnation_tol, oscillation_window, oscillation_tol, NormForPicard, MinSquareProblem, QRSwitch, StiffnessMatrixSwitch):
    W_space = Spaces["W"]

    w = Auxiliary["w"]
    w_t = Auxiliary["w_t"]
    w_k = Auxiliary["w_k"]

    mesh = w.function_space().mesh()
    dx_local = dx(domain=mesh)

    converged = False
    iterations = None
    e_abs_history = []

    active_keys = [key for key in Tests if key in Trials and Tests[key] is not None and Trials[key] is not None]

    MassForm = sum((inner(Trials[key], Tests[key]) * dx_local for key in active_keys), 0)
    StiffnessForm = sum((inner(grad(Trials[key]), grad(Tests[key])) * dx_local for key in active_keys), 0)

    NewtonArguments = {"bcs": bcs, "solver_parameters": NewtonSolverParameters}
    LinearArguments = {"bcs": bcs, "solver_parameters": LinearSolverParameters}

    if nullspace is not None:
        NewtonArguments["nullspace"] = nullspace
        LinearArguments["nullspace"] = nullspace

    def BuildNormMatrix():
        if NormForPicard == 0:
            G_k = PETSc.Mat().createAIJ([W_space.dim(), W_space.dim()])
            G_k.setUp()
            G_diag = G_k.createVecRight()
            G_diag.set(1.0)
            G_k.setDiagonal(G_diag)
            G_k.assemble()
            return G_k

        elif NormForPicard == 1:
            return assemble(MassForm).petscmat

        elif NormForPicard == 2:
            return assemble(MassForm + StiffnessForm).petscmat

        else:
            raise ValueError("NormForPicard must be 0, 1 or 2.")

    def FunctionArray(function):
        with function.dat.vec_ro as vector:
            return vector.getArray().copy()

    def CheckConvergence(e_abs, iteration):
        nonlocal converged

        e_abs_history.append(e_abs)

        if e_abs < tol:
            converged = True
            return True

        if len(e_abs_history) >= stagnation_window:
            recent = np.array(e_abs_history[-stagnation_window:])

            if (recent.max() - recent.min()) / max(recent.mean(), 1e-30) < stagnation_tol:
                LogPrint(f"    STAGNATION detected at iteration {iteration}.")
                return True

        if len(e_abs_history) >= oscillation_window:
            recent = np.array(e_abs_history[-oscillation_window:])
            differences = np.diff(recent)

            if np.all(differences[:-1] * differences[1:] < 0) and np.max(np.abs(differences)) / max(np.mean(np.abs(recent)), 1e-30) > oscillation_tol:
                LogPrint(f"    OSCILLATION detected at iteration {iteration}.")
                return True

        return False

    def ComputeNorms(G_k, w_current, w_previous):
        dw = Function(W_space)
        dw.assign(w_current - w_previous)

        with dw.dat.vec_ro as dw_vec, w_current.dat.vec_ro as w_vec:
            G_dw = dw_vec.duplicate()
            G_w = w_vec.duplicate()

            G_k.mult(dw_vec, G_dw)
            G_k.mult(w_vec, G_w)

            e_abs = np.sqrt(max(dw_vec.dot(G_dw), 0.0))
            e_rel = e_abs / max(np.sqrt(max(w_vec.dot(G_w), 0.0)), 1e-30)

        return e_abs, e_rel

    def SolvePicardStep():
        solve(a == L, w, **LinearArguments)

    if NonLinearSolver == 1:
        solve(F == 0, w, **NewtonArguments)
        return w, None, True

    elif NonLinearSolver == 2:
        w_k.assign(w_t)

        for k in range(max_k):
            SolvePicardStep()

            e_abs = norm(w - w_k)
            e_rel = e_abs / max(norm(w), 1e-30)

            LogPrint(f"    {k+1} Picard abs norm {e_abs:.5e}, rel norm {e_rel:.5e}")

            iterations = k + 1

            if CheckConvergence(e_abs, k + 1):
                break

            w_k.assign(w)

    elif NonLinearSolver == 3:
        if MinSquareProblem == 1:
            w_k.assign(w_t)

            m = 3
            beta = 1

            w_i = []
            F_i = []

            G_k = BuildNormMatrix()

            for k in range(max_k):
                w_i.append(w_k.copy(deepcopy=True))

                SolvePicardStep()

                f_i = Function(W_space)
                f_i.assign(w - w_k)
                F_i.append(f_i.copy(deepcopy=True))

                if len(F_i) > m:
                    F_i.pop(0)
                    w_i.pop(0)

                m_k = min(k + 1, m)

                F_r = np.column_stack([FunctionArray(f) for f in F_i])
                FTF = F_r.T @ F_r

                A = np.zeros((m_k + 1, m_k + 1))
                A[:m_k, :m_k] = 2 * FTF
                A[:m_k, m_k] = 1
                A[m_k, :m_k] = 1

                B = np.zeros(m_k + 1)
                B[m_k] = 1

                sol = np.linalg.solve(A, B)
                alpha = sol[:m_k]

                w.assign(0)

                for i in range(m_k):
                    w += (1-beta) * float(alpha[i]) * w_i[i] + beta * float(alpha[i]) * (F_i[i] + w_i[i])

                e_abs, e_rel = ComputeNorms(G_k, w, w_k)

                LogPrint(f"    {k+1} Picard abs norm {e_abs:.5e}, rel norm {e_rel:.5e}")

                iterations = k + 1

                if CheckConvergence(e_abs, k + 1):
                    break

                w_k.assign(w)

        elif MinSquareProblem == 2:
            w_k.assign(w_t)

            m = 3
            beta = 1

            w_i = []
            F_i = []

            G_k = BuildNormMatrix()

            for k in range(max_k):
                w_i.append(w_k.copy(deepcopy=True))

                SolvePicardStep()

                f_i = Function(W_space)
                f_i.assign(w - w_k)
                F_i.append(f_i.copy(deepcopy=True))

                if len(F_i) > m:
                    F_i.pop(0)
                    w_i.pop(0)

                m_k = min(k + 1, m)
                m_hat = m_k - 1

                F_r = np.column_stack([FunctionArray(f) for f in F_i])

                P = np.vstack((-np.ones((1, m_hat)), np.eye(m_hat)))
                D = F_r @ P

                Q_fac, R_fac = np.linalg.qr(D, mode="reduced")
                r_0 = F_r @ np.vstack(([[1.0]], np.zeros((m_hat, 1))))

                if m_hat == 0:
                    alpha = np.array([[1.0]])
                else:
                    alphah = np.linalg.solve(R_fac, -(Q_fac.T @ r_0))
                    alpha = np.vstack(([[1.0]], np.zeros((m_hat, 1)))) + P @ alphah

                w.assign(0)

                for i in range(m_k):
                    w += (1-beta) * float(alpha[i, 0]) * w_i[i] + beta * float(alpha[i, 0]) * (F_i[i] + w_i[i])

                e_abs, e_rel = ComputeNorms(G_k, w, w_k)

                LogPrint(f"    {k+1} Picard abs norm {e_abs:.5e}, rel norm {e_rel:.5e}")

                iterations = k + 1

                if CheckConvergence(e_abs, k + 1):
                    break

                w_k.assign(w)

        elif MinSquareProblem == 3:
            w_k.assign(w_t)

            w_i = []
            F_i = []

            if StiffnessMatrixSwitch == 1:
                G = assemble(MassForm + StiffnessForm)

            elif StiffnessMatrixSwitch == 0:
                G = assemble(MassForm)

            else:
                raise ValueError("StiffnessMatrixSwitch must be 0 or 1.")

            G = G.petscmat

            G_k = BuildNormMatrix()

            C = G.copy()

            ksp = PETSc.KSP().create()
            ksp.setOperators(C)
            ksp.setType("preonly")

            pc = ksp.getPC()
            pc.setType("cholesky")

            ksp.setUp()

            for k in range(max_k):
                w_i.append(w_k.copy(deepcopy=True))

                SolvePicardStep()

                f_i = Function(W_space)
                f_i.assign(w - w_k)
                F_i.append(f_i.copy(deepcopy=True))

                if len(F_i) > m:
                    F_i.pop(0)
                    w_i.pop(0)

                m_k = min(k + 1, m)
                m_hat = m_k - 1

                F_r = np.column_stack([FunctionArray(f) for f in F_i])

                P = np.vstack((-np.ones((1, m_hat)), np.eye(m_hat)))
                D = F_r @ P

                D_H1 = np.zeros_like(D)

                for i in range(m_hat):
                    d = PETSc.Vec().createWithArray(D[:, i])
                    d_H1 = d.duplicate()
                    C.multTranspose(d, d_H1)
                    D_H1[:, i] = d_H1.getArray().copy()

                r_0 = F_r @ np.vstack(([[1.0]], np.zeros((m_hat, 1))))

                r_0_vec = PETSc.Vec().createWithArray(r_0[:, 0])
                r_0_H1 = r_0_vec.duplicate()

                C.multTranspose(r_0_vec, r_0_H1)

                r_0_H1 = r_0_H1.getArray().copy().reshape(-1, 1)

                if m_hat == 0:
                    alpha = np.array([[1.0]])

                else:
                    if QRSwitch == 1:
                        Q_fac, R_fac = np.linalg.qr(D_H1, mode="reduced")
                        alphah = np.linalg.solve(R_fac, -(Q_fac.T @ r_0_H1))
                        alpha = np.vstack(([[1.0]], np.zeros((m_hat, 1)))) + P @ alphah

                    else:
                        alphah = np.linalg.solve(D.T @ D_H1, -(D.T @ r_0_H1))
                        alpha = np.vstack(([[1.0]], np.zeros((m_hat, 1)))) + P @ alphah

                w.assign(0)

                with w.dat.vec as wvec:
                    for i in range(m_k):
                        with w_i[i].dat.vec_ro as wi:
                            wvec.axpy(float(alpha[i, 0]), wi)

                        with F_i[i].dat.vec_ro as fi:
                            wvec.axpy(float(beta * alpha[i, 0]), fi)

                e_abs, e_rel = ComputeNorms(G_k, w, w_k)
                LogPrint(f"    {k+1} Picard abs norm {e_abs:.5e}, rel norm {e_rel:.5e}")

                iterations = k + 1

                if CheckConvergence(e_abs, k + 1):
                    break

                w_k.assign(w)

        else:
            raise ValueError("MinSquareProblem must be 1, 2 or 3.")

    else:
        raise ValueError("NonLinearSolver must be 1, 2 or 3.")

    return w, iterations, converged
    def EquationSolver(NonLinearSolver, max_k, tol, m, beta, F, a, L, bcs, w, w_t, w_k, W_space, v_h, v_u, v_t_h, v_t_u, LogPrint, stagnation_window, stagnation_tol, oscillation_window, oscillation_tol, NormForPicard, MinSquareProblem, QRSwitch, StiffnessMatrixSwitch):

        converged = False

        if NonLinearSolver == 1: # Newton

            solve(F == 0, w, bcs=bcs, solver_parameters={"snes_type": "newtonls", "snes_monitor": None, "snes_converged_reason": None, "snes_linesearch_type": "basic", "snes_max_it": 200, "ksp_type": "gmres", "ksp_monitor": None, "ksp_converged_reason": None, "ksp_error_if_not_converged": True, "pc_type": "lu"})

        elif NonLinearSolver == 2: # Picard

            w_k.assign(w_t)
            e_abs_history = []

            for k in range(max_k):

                solve(a == L, w, bcs=bcs, solver_parameters={"snes_type": "ksponly", "ksp_type": "preonly", "pc_type": "lu"})

                e_abs = norm(w - w_k)
                e_rel = e_abs / max(norm(w), 1e-30)
                e_abs_history.append(e_abs)

                LogPrint(f"    {k+1} Picard abs norm {e_abs:.5e}, rel norm {e_rel:.5e}")

                if e_abs < tol:
                    converged = True
                    break

                if len(e_abs_history) >= stagnation_window:
                    recent = np.array(e_abs_history[-stagnation_window:])

                    if (recent.max() - recent.min()) / max(recent.mean(), 1e-30) < stagnation_tol:
                        LogPrint(f"    STAGNATION detected at iteration {k+1}.")
                        break

                if len(e_abs_history) >= oscillation_window:
                    recent = np.array(e_abs_history[-oscillation_window:])
                    differences = np.diff(recent)

                    if np.all(differences[:-1] * differences[1:] < 0) and np.max(np.abs(differences)) / max(np.mean(np.abs(recent)), 1e-30) > oscillation_tol:
                        LogPrint(f"    OSCILLATION detected at iteration {k+1}.")
                        break

                w_k.assign(w)

        elif NonLinearSolver == 3: # Picard + AA

            e_abs_history = []

            if MinSquareProblem == 1: # Lagrange Multipliers

                w_k.assign(w_t)
                m = 3
                beta = 1

                w_i = []
                F_i = []

                for k in range(max_k):

                    w_i.append(w_k.copy(deepcopy=True))

                    solve(a == L, w, bcs=bcs, solver_parameters={"snes_type": "ksponly", "ksp_type": "preonly", "pc_type": "lu"})

                    f_i = Function(W_space)
                    f_i.assign(w - w_k)
                    F_i.append(f_i.copy(deepcopy=True))

                    if len(F_i) > m:
                        F_i.pop(0)
                        w_i.pop(0)

                    if NormForPicard == 0:
                        G_k = PETSc.Mat().createAIJ([W_space.dim(), W_space.dim()])
                        G_k.setUp()
                        G_diag = G_k.createVecRight()
                        G_diag.set(1.0)
                        G_k.setDiagonal(G_diag)

                    elif NormForPicard == 1:
                        G_k = assemble(v_t_h * v_h * dx + v_t_u * v_u * dx).petscmat

                    elif NormForPicard == 2:
                        G_k = assemble(v_t_h * v_h * dx + v_t_u * v_u * dx + inner(grad(v_t_h), grad(v_h)) * dx + inner(grad(v_t_u), grad(v_u)) * dx).petscmat

                    m_k = min(k+1, m)

                    F_r = np.column_stack([(lambda f: f.dat.vec_ro.__enter__().getArray().copy())(f) for f in F_i])
                    FTF = F_r.T @ F_r

                    A = np.zeros((m_k + 1, m_k + 1))
                    A[:m_k, :m_k] = 2 * FTF
                    A[:m_k, m_k] = 1
                    A[m_k, :m_k] = 1

                    B = np.zeros(m_k + 1)
                    B[m_k] = 1

                    sol = np.linalg.solve(A, B)
                    alpha = sol[:m_k]

                    w.assign(0)
                    for i in range(m_k):
                        w += (1-beta) * float(alpha[i]) * w_i[i] + beta * float(alpha[i]) * (F_i[i] + w_i[i])

                    dw = Function(W_space)
                    dw.assign(w - w_k)

                    with dw.dat.vec_ro as dw_vec, w.dat.vec_ro as w_vec:
                        G_dw = dw_vec.duplicate()
                        G_w = w_vec.duplicate()

                        G_k.mult(dw_vec, G_dw)
                        G_k.mult(w_vec, G_w)

                        e_abs = np.sqrt(dw_vec.dot(G_dw))
                        e_rel = e_abs / max(np.sqrt(w_vec.dot(G_w)), 1e-30)

                    e_abs_history.append(e_abs)
                    LogPrint(f"    {k+1} Picard abs norm {e_abs:.5e}, rel norm {e_rel:.5e}")

                    if e_abs < tol:
                        converged = True
                        break

                    if len(e_abs_history) >= stagnation_window:
                        recent = np.array(e_abs_history[-stagnation_window:])

                        if (recent.max() - recent.min()) / max(recent.mean(), 1e-30) < stagnation_tol:
                            LogPrint(f"    STAGNATION detected at iteration {k+1}.")
                            break

                    if len(e_abs_history) >= oscillation_window:
                        recent = np.array(e_abs_history[-oscillation_window:])
                        differences = np.diff(recent)

                        if np.all(differences[:-1] * differences[1:] < 0) and np.max(np.abs(differences)) / max(np.mean(np.abs(recent)), 1e-30) > oscillation_tol:
                            LogPrint(f"    OSCILLATION detected at iteration {k+1}.")
                            break

                    w_k.assign(w)

            elif MinSquareProblem == 2: # a_0 = 1 - sum(a_hat) + QR (L2)

                w_k.assign(w_t)
                m = 3
                beta = 1

                w_i = []
                F_i = []

                for k in range(max_k):

                    w_i.append(w_k.copy(deepcopy=True))

                    solve(a == L, w, bcs=bcs, solver_parameters={"snes_type": "ksponly", "ksp_type": "preonly", "pc_type": "lu"})

                    f_i = Function(W_space)
                    f_i.assign(w - w_k)
                    F_i.append(f_i.copy(deepcopy=True))

                    if len(F_i) > m:
                        F_i.pop(0)
                        w_i.pop(0)

                    if NormForPicard == 0:
                        G_k = PETSc.Mat().createAIJ([W_space.dim(), W_space.dim()])
                        G_k.setUp()
                        G_diag = G_k.createVecRight()
                        G_diag.set(1.0)
                        G_k.setDiagonal(G_diag)

                    elif NormForPicard == 1:
                        G_k = assemble(v_t_h * v_h * dx + v_t_u * v_u * dx).petscmat

                    elif NormForPicard == 2:
                        G_k = assemble(v_t_h * v_h * dx + v_t_u * v_u * dx + inner(grad(v_t_h), grad(v_h)) * dx + inner(grad(v_t_u), grad(v_u)) * dx).petscmat

                    m_k = min(k+1, m)
                    m_hat = m_k - 1

                    F_r = np.column_stack([(lambda f: f.dat.vec_ro.__enter__().getArray().copy())(f) for f in F_i])
                    P = np.vstack((-np.ones((1, m_hat)), np.eye(m_hat)))
                    D = F_r @ P

                    Q_fac, R_fac = np.linalg.qr(D, mode="reduced")
                    r_0 = F_r @ np.vstack(([[1.0]], np.zeros((m_hat, 1))))

                    if m_hat == 0:
                        alpha = np.array([[1.0]])
                    else:
                        alphah = np.linalg.solve(R_fac, -(Q_fac.T @ r_0))
                        alpha = np.vstack(([[1.0]], np.zeros((m_hat, 1)))) + P @ alphah

                    w.assign(0)
                    for i in range(m_k):
                        w += (1-beta) * float(alpha[i, 0]) * w_i[i] + beta * float(alpha[i, 0]) * (F_i[i] + w_i[i])

                    dw = Function(W_space)
                    dw.assign(w - w_k)

                    with dw.dat.vec_ro as dw_vec, w.dat.vec_ro as w_vec:
                        G_dw = dw_vec.duplicate()
                        G_w = w_vec.duplicate()

                        G_k.mult(dw_vec, G_dw)
                        G_k.mult(w_vec, G_w)

                        e_abs = np.sqrt(dw_vec.dot(G_dw))
                        e_rel = e_abs / max(np.sqrt(w_vec.dot(G_w)), 1e-30)

                    e_abs_history.append(e_abs)
                    LogPrint(f"    {k+1} Picard abs norm {e_abs:.5e}, rel norm {e_rel:.5e}")

                    if e_abs < tol:
                        converged = True
                        break

                    if len(e_abs_history) >= stagnation_window:
                        recent = np.array(e_abs_history[-stagnation_window:])

                        if (recent.max() - recent.min()) / max(recent.mean(), 1e-30) < stagnation_tol:
                            LogPrint(f"    STAGNATION detected at iteration {k+1}.")
                            break

                    if len(e_abs_history) >= oscillation_window:
                        recent = np.array(e_abs_history[-oscillation_window:])
                        differences = np.diff(recent)

                        if np.all(differences[:-1] * differences[1:] < 0) and np.max(np.abs(differences)) / max(np.mean(np.abs(recent)), 1e-30) > oscillation_tol:
                            LogPrint(f"    OSCILLATION detected at iteration {k+1}.")
                            break

                    w_k.assign(w)

            elif MinSquareProblem == 3: # a_0 = 1 - sum(a_hat) + QR (H1 or L2)

                w_k.assign(w_t)

                w_i = []
                F_i = []

                if StiffnessMatrixSwitch == 1:
                    G = assemble(v_t_h * v_h * dx + v_t_u * v_u * dx + inner(grad(v_t_h), grad(v_h)) * dx + inner(grad(v_t_u), grad(v_u)) * dx)
                elif StiffnessMatrixSwitch == 0:
                    G = assemble(v_t_h * v_h * dx + v_t_u * v_u * dx)

                if NormForPicard == 0:
                    G_k = PETSc.Mat().createAIJ([W_space.dim(), W_space.dim()])
                    G_k.setUp()
                    G_diag = G_k.createVecRight()
                    G_diag.set(1.0)
                    G_k.setDiagonal(G_diag)

                elif NormForPicard == 1:
                    G_k = assemble(v_t_h * v_h * dx + v_t_u * v_u * dx).petscmat

                elif NormForPicard == 2:
                    G_k = assemble(v_t_h * v_h * dx + v_t_u * v_u * dx + inner(grad(v_t_h), grad(v_h)) * dx + inner(grad(v_t_u), grad(v_u)) * dx).petscmat

                G = G.petscmat

                C = G.copy()
                ksp = PETSc.KSP().create()
                ksp.setOperators(C)
                ksp.setType("preonly")
                pc = ksp.getPC()
                pc.setType("cholesky")
                ksp.setUp()

                for k in range(max_k):

                    w_i.append(w_k.copy(deepcopy=True))

                    solve(a == L, w, bcs=bcs, solver_parameters={"snes_type": "ksponly", "ksp_type": "preonly", "pc_type": "lu"})

                    f_i = Function(W_space)
                    f_i.assign(w - w_k)
                    F_i.append(f_i.copy(deepcopy=True))

                    if len(F_i) > m:
                        F_i.pop(0)
                        w_i.pop(0)

                    m_k = min(k+1, m)
                    m_hat = m_k - 1

                    F_r = np.column_stack([(lambda f: f.dat.vec_ro.__enter__().getArray().copy())(f) for f in F_i])
                    P = np.vstack((-np.ones((1, m_hat)), np.eye(m_hat)))
                    D = F_r @ P
                    D_H1 = np.zeros_like(D)

                    for i in range(m_hat):
                        d = PETSc.Vec().createWithArray(D[:, i])
                        d_H1 = d.duplicate()
                        C.multTranspose(d, d_H1)
                        D_H1[:, i] = d_H1.getArray().copy()

                    r_0 = F_r @ np.vstack(([[1.0]], np.zeros((m_hat, 1))))

                    r_0_vec = PETSc.Vec().createWithArray(r_0[:, 0])
                    r_0_H1 = r_0_vec.duplicate()
                    C.multTranspose(r_0_vec, r_0_H1)
                    r_0_H1 = r_0_H1.getArray().copy().reshape(-1, 1)

                    if m_hat == 0:
                        alpha = np.array([[1.0]])
                    else:
                        if QRSwitch == 1:
                            Q_fac, R_fac = np.linalg.qr(D_H1, mode="reduced")
                            alphah = np.linalg.solve(R_fac, -(Q_fac.T @ r_0_H1))
                            alpha = np.vstack(([[1.0]], np.zeros((m_hat, 1)))) + P @ alphah
                        else:
                            alphah = np.linalg.solve(D.T @ D_H1, -(D.T @ r_0_H1))
                            alpha = np.vstack(([[1.0]], np.zeros((m_hat, 1)))) + P @ alphah

                    w.assign(0)

                    with w.dat.vec as wvec:
                        for i in range(m_k):
                            with w_i[i].dat.vec_ro as wi:
                                wvec.axpy(float(alpha[i, 0]), wi)

                            with F_i[i].dat.vec_ro as fi:
                                wvec.axpy(float(beta * alpha[i, 0]), fi)

                    dw = Function(W_space)
                    dw.assign(w - w_k)

                    with dw.dat.vec_ro as dw_vec, w.dat.vec_ro as w_vec:
                        G_dw = dw_vec.duplicate()
                        G_w = w_vec.duplicate()

                        G_k.mult(dw_vec, G_dw)
                        G_k.mult(w_vec, G_w)

                        e_abs = np.sqrt(dw_vec.dot(G_dw))
                        e_rel = e_abs / max(np.sqrt(w_vec.dot(G_w)), 1e-30)

                    e_abs_history.append(e_abs)
                    LogPrint(f"    {k+1} Picard abs norm {e_abs:.5e}, rel norm {e_rel:.5e}")

                    if e_abs < tol:
                        converged = True
                        break

                    if len(e_abs_history) >= stagnation_window:
                        recent = np.array(e_abs_history[-stagnation_window:])

                        if (recent.max() - recent.min()) / max(recent.mean(), 1e-30) < stagnation_tol:
                            LogPrint(f"    STAGNATION detected at iteration {k+1}.")
                            break

                    if len(e_abs_history) >= oscillation_window:
                        recent = np.array(e_abs_history[-oscillation_window:])
                        differences = np.diff(recent)

                        if np.all(differences[:-1] * differences[1:] < 0) and np.max(np.abs(differences)) / max(np.mean(np.abs(recent)), 1e-30) > oscillation_tol:
                            LogPrint(f"    OSCILLATION detected at iteration {k+1}.")
                            break

                    w_k.assign(w)

        if NonLinearSolver == 1:
            return w, None, True
        else:
            return w, k + 1, converged

def FileValue(value):
    value = float(value)

    if value == 0:
        return "0"

    if value.is_integer():
        return str(int(value))

    exponent = 0

    while abs(value) < 1:
        value *= 10
        exponent -= 1

    while abs(value) >= 10:
        value /= 10
        exponent += 1

    mantissa = int(value * 100)
    exponent -= 2

    return f"{mantissa}e{exponent}"

def OutputDirectory(base_dir, MeshSelection, GovEq, NonLinearSolver, StabilizationMethod, MinSquareProblem, QRSwitch, StiffnessMatrixSwitch, InitialCondition, NormForPicard):
    MeshNames = {1: "Von Karman 2D",
                 2: "PUCV 2D",
                 3: "Rectangular 2D",
                 4: "Lid Driven Cavity 2D",
                 5: "BackwardFacing Step 2D",
                 6: "BackwardFacing Step 2D + Obstacle",
                 7: "Rectangular Channel 1D",
                 8: "Rectangular Channel 2D"}

    SolverNames = {1: "Newton",
                   2: "Picard",
                   3: "Picard + AA"}

    if MeshSelection in (1, 2, 3, 4, 5, 6):
        RegimeNames = {1: "Steady",
                       2: "Unsteady",
                       3: "Steady",
                       4: "Unsteady"}
        
        PolynomialNames = {1: "P2 P1",
                           2: "P2 P1",
                           3: "P1 P1",
                           4: "P1 P1"}

    elif MeshSelection == 7:
        RegimeNames = {1: "Steady",
                       2: "Unsteady",
                       3: "Unsteady",
                       4: "Steady",
                       5: "Unsteady",
                       6: "Unsteady"}
        
        PolynomialNames = {1: "P1",
                           2: "P1 P1",
                           3: "P2 P1",
                           4: "P2",
                           5: "P1 P2",
                           6: "P2 P2"}

    elif MeshSelection == 8:
        RegimeNames = {
            1: "Steady",
            2: "Unsteady",
            3: "Steady",
            4: "Unsteady"}
        
        PolynomialNames = {
            1: "P1 P1",
            2: "P1 P2",
            3: "P2 P1",
            4: "P2 P2"}

    else:
        raise ValueError(f"Invalid MeshSelection: {MeshSelection}")

    if MeshSelection not in MeshNames:
        raise ValueError(f"MeshSelection {MeshSelection} has no associated mesh name.")

    if GovEq not in RegimeNames or GovEq not in PolynomialNames:
        raise ValueError(f"Invalid GovEq {GovEq} for MeshSelection {MeshSelection}.")

    if NonLinearSolver not in SolverNames:
        raise ValueError(f"Invalid NonLinearSolver: {NonLinearSolver}")

    folder_name = f"{RegimeNames[GovEq]} {SolverNames[NonLinearSolver]} {PolynomialNames[GovEq]}"

    if MeshSelection in (1, 2, 3, 4, 5, 6) and GovEq in (3, 4):
        folder_name += f" St{StabilizationMethod}"

    elif MeshSelection in (7, 8) and StabilizationMethod != 0:
        folder_name += f" St{StabilizationMethod}"

    if MeshSelection in (1, 2, 3, 4, 5, 6):
        folder_name += f" IC{InitialCondition}"

    output_dir = os.path.join(base_dir, MeshNames[MeshSelection], folder_name)

    if NonLinearSolver == 3:
        if MinSquareProblem in (1, 2):
            AndersonNorm = "l2"

        elif MinSquareProblem == 3:
            AndersonNorm = "H1" if StiffnessMatrixSwitch == 1 else "L2"

        else:
            raise ValueError(f"Invalid MinSquareProblem: {MinSquareProblem}")

        output_dir = os.path.join(output_dir, f"MinSqP{MinSquareProblem} {AndersonNorm} QR{QRSwitch} NfP{NormForPicard}")

    os.makedirs(output_dir, exist_ok=True)
    return output_dir

def SimulationName(MeshSelection, EqParameters, InletCondition, U, Re, h_mesh, NonLinearSolver, beta, m, GovEq, dt, T):
    format_value = lambda value: "None" if value is None else FileValue(value)

    name = f"hMesh{format_value(h_mesh)}"

    # Navier-Stokes 2D
    if MeshSelection in (1, 2, 3, 4, 5, 6):
        name += f"_U{format_value(U)}_Re{format_value(Re)}_nu{format_value(EqParameters[0])}_rho{format_value(EqParameters[1])}"

        if NonLinearSolver == 3:
            name += f"_b{format_value(beta)}_m{format_value(m)}"

        if GovEq in (2, 4):
            name += f"_dt{format_value(float(dt))}_T{format_value(T)}"

    # Rectangular Channel 1D
    elif MeshSelection == 7:
        condition, values = InletCondition

        if len(values) != 2:
            raise ValueError("InletCondition must contain exactly two boundary values.")

        if GovEq in (1, 4):
            if condition != 1:
                raise ValueError("For the Water Surface Profile problem, InletCondition must use selector 1.")

            variable_names = ("hIn", "hOut")

        elif GovEq in (2, 3, 5, 6):
            variable_names = {1: ("hIn", "hOut"),
                              2: ("uIn", "uOut"),
                              3: ("hIn", "uOut"),
                              4: ("uIn", "hOut")}.get(condition)

            if variable_names is None:
                raise ValueError(f"Invalid InletCondition selector for Saint-Venant 1D: {condition}")

        else:
            raise ValueError(f"Invalid GovEq for MeshSelection 7: {GovEq}")

        boundary_name = "_".join(f"{variable}{format_value(value)}" for variable, value in zip(variable_names, values))

        name += f"_n{format_value(EqParameters[0][0])}_nObstacle{format_value(EqParameters[0][1])}_B{format_value(EqParameters[1])}_Q{format_value(EqParameters[2])}_BC{condition}_{boundary_name}"

        if GovEq in (2, 3, 5, 6):
            name += f"_U{format_value(U)}"

        if NonLinearSolver == 3:
            name += f"_b{format_value(beta)}_m{format_value(m)}"

        if GovEq in (2, 3, 5, 6):
            name += f"_dt{format_value(float(dt))}_T{format_value(T)}"

    # Rectangular Channel 2D
    elif MeshSelection == 8:
        raise NotImplementedError("SimulationName for MeshSelection 8 requires the definition of its EqParameters and InletCondition.")

    else:
        raise ValueError(f"Invalid MeshSelection: {MeshSelection}")

    return name

def SimulationLog(MeshSelection, GovEq, StabilizationMethod, InitialCondition, InletCondition, EqParameters, NonLinearSolver, beta, m, max_k, tol, stagn_win, stagn_tol, oscil_win, oscil_tol, dt, T, MinSquareProblem, QRSwitch, StiffnessMatrixSwitch, NormForPicard, U, Re, h_mesh, output_dir, simulation_name):
    MeshNames = {1: "Von Karman 2D",
                 2: "Canal PUCV 2D",
                 3: "Rectangular 2D",
                 4: "Lid Driven Cavity 2D",
                 5: "BackwardFacing Step 2D",
                 6: "BackwardFacing Step 2D + Obstacle",
                 7: "Rectangular Channel 1D",
                 8: "Rectangular Channel 2D"}

    NonLinearSolverNames = {1: "Newton",
                            2: "Picard",
                            3: "Picard + AA"}

    InitialConditions = {1: "Quiescent",
                         2: "Linear Steady"}

    if MeshSelection in (1, 2, 3, 4, 5, 6):
        GovEqNames = {1: "Single phase Incompressible Navier-Stokes Equation (P2, P1) Steady",
                      2: "Single phase Incompressible Navier-Stokes Equation (P2, P1) Unsteady",
                      3: "Single phase Incompressible Navier-Stokes Equation (P1, P1) Steady",
                      4: "Single phase Incompressible Navier-Stokes Equation (P1, P1) Unsteady"}

    elif MeshSelection == 7:
        GovEqNames = {1: "Water Surface Profile Equations (P1) Steady",
                      2: "Saint-Venant Equations 1D (P1, P1) Unsteady",
                      3: "Saint-Venant Equations 1D (P2, P1) Unsteady",
                      4: "Water Surface Profile Equations (P2) Steady",
                      5: "Saint-Venant Equations 1D (P1, P2) Unsteady",
                      6: "Saint-Venant Equations 1D (P2, P2) Unsteady"}

    elif MeshSelection == 8:
        GovEqNames = {1: "Saint-Venant Equations 2D (P1, P1) Steady",
                      2: "Saint-Venant Equations 2D (P1, P2) Unsteady",
                      3: "Saint-Venant Equations 2D (P2, P1) Steady",
                      4: "Saint-Venant Equations 2D (P2, P2) Unsteady"}

    else:
        raise ValueError(f"Invalid MeshSelection: {MeshSelection}")

    if GovEq not in GovEqNames:
        raise ValueError(f"Invalid GovEq {GovEq} for MeshSelection {MeshSelection}.")

    if NonLinearSolver not in NonLinearSolverNames:
        raise ValueError(f"Invalid NonLinearSolver: {NonLinearSolver}")

    log_name = f"log_{simulation_name}.log"
    log_path = os.path.join(output_dir, log_name)
    log_file = open(log_path, "w", encoding="utf-8")

    def LogPrint(message=""):
        print(message)
        log_file.write(str(message) + "\n")
        log_file.flush()

    LogPrint(f"Mesh = {MeshNames[MeshSelection]}")
    LogPrint(f"Maximum point spacing h_mesh = {h_mesh}")
    LogPrint(f"Governing Equation = {GovEqNames[GovEq]}")

    if MeshSelection in (1, 2, 3, 4, 5, 6):
        LogPrint(f"{InitialConditions[InitialCondition]} initial condition")

        if GovEq in (3, 4):
            LogPrint(f"Stabilization Method = {StabilizationMethod}")

        LogPrint(f"Density = {EqParameters[1]} [kg/m^3]")
        LogPrint(f"Dynamic Viscosity = {EqParameters[0]} [Pa*s]")

        if U is not None:
            LogPrint(f"Max velocity = {U} [m/s]")
            LogPrint(f"Reynolds number = {Re}")

    elif MeshSelection == 7:
        LogPrint(f"Manning coefficient (Channel) = {EqParameters[0][0]} [s/m^(1/3)]")
        LogPrint(f"Manning coefficient (Obstacle) = {EqParameters[0][1]} [s/m^(1/3)]")
        LogPrint(f"Channel width B = {EqParameters[1]} [m]")
        LogPrint(f"Discharge Q = {EqParameters[2]} [m^3/s]")

        if StabilizationMethod != 0:
            LogPrint(f"Stabilization Method = {StabilizationMethod}")

        condition, values = InletCondition

        if len(values) != 2:
            raise ValueError("InletCondition must contain exactly two boundary values.")

        if GovEq in (1, 4):
            if condition != 1:
                raise ValueError("Water Surface Profile requires InletCondition selector 1.")

            variable_names = ("Inlet water depth", "Outlet water depth")

        else:
            variable_names = {1: ("Inlet water depth", "Outlet water depth"),
                              2: ("Inlet velocity", "Outlet velocity"),
                              3: ("Inlet water depth", "Outlet velocity"),
                              4: ("Inlet velocity", "Outlet water depth")}.get(condition)

            if variable_names is None:
                raise ValueError(f"Invalid InletCondition selector for Saint-Venant 1D: {condition}")

        LogPrint(f"Boundary Condition Selector = {condition}")

        for variable, value in zip(variable_names, values):
            if value is not None:
                unit = "[m]" if "depth" in variable else "[m/s]"
                LogPrint(f"{variable} = {value} {unit}")

            else:
                LogPrint(f"{variable} = Not prescribed")

        if GovEq in (2, 3, 5, 6) and U is not None:
            LogPrint(f"Mean inlet velocity U = {U} [m/s]")

    elif MeshSelection == 8:
        if StabilizationMethod != 0:
            LogPrint(f"Stabilization Method = {StabilizationMethod}")

        LogPrint("Detailed EqParameters and InletCondition logging pending their definition.")

    LogPrint("")
    LogPrint(f"Non Linear Solver = {NonLinearSolverNames[NonLinearSolver]}")

    if NonLinearSolver == 3:
        LogPrint(f"beta = {beta}")
        LogPrint(f"m = {m}")

    if NonLinearSolver in (2, 3):
        LogPrint(f"max k = {max_k}")
        LogPrint(f"Tolerance for Picard solver = {tol}")
        LogPrint(f"Stagnation window = {stagn_win}")
        LogPrint(f"Tolerance for stagnation = {stagn_tol}")
        LogPrint(f"Oscillation window = {oscil_win}")
        LogPrint(f"Tolerance for oscillation = {oscil_tol}")

    IsUnsteady = ((MeshSelection in (1, 2, 3, 4, 5, 6) and GovEq in (2, 4))
                  or (MeshSelection == 7 and GovEq in (2, 3, 5, 6))
                  or (MeshSelection == 8 and GovEq in (2, 4)))

    if IsUnsteady:
        LogPrint(f"dt = {float(dt)} [s]")
        LogPrint(f"Simulation time = {T} [s]")

    if NonLinearSolver == 3:
        LogPrint(f"Min Square Problem = {MinSquareProblem}")
        LogPrint(f"QR = {QRSwitch}")

        if MinSquareProblem == 3:
            AndersonNorm = "H1" if StiffnessMatrixSwitch == 1 else "L2"
            LogPrint(f"Anderson Norm = {AndersonNorm}")

        elif MinSquareProblem in (1, 2):
            LogPrint("Anderson Norm = l2")

        else:
            raise ValueError(f"Invalid MinSquareProblem: {MinSquareProblem}")

        if NormForPicard == 0:
            LogPrint("Picard Norm = l2")

        elif NormForPicard == 1:
            LogPrint("Picard Norm = L2")

        elif NormForPicard == 2:
            LogPrint("Picard Norm = H1")

    LogPrint("")
    return log_file, LogPrint, log_path

def ConfigureSolverParameters(MeshSelection, NonLinearSolver):
    LinearSolverParameters = {}
    NewtonSolverParameters = {}

    if MeshSelection not in (1, 3, 4, 5, 6, 7, 8):
        raise ValueError(f"Unsupported MeshSelection: {MeshSelection}")

    if NonLinearSolver == 1:
        if MeshSelection in (1, 2, 3, 5, 6, 8):
            NewtonSolverParameters = {"snes_type": "newtonls", "snes_monitor": None, "ksp_type": "gmres", "pc_type": "lu"}

        elif MeshSelection == 4:
            NewtonSolverParameters = {"snes_type": "newtonls", "snes_monitor": None, "ksp_type": "gmres", "pc_type": "ilu"}

        elif MeshSelection == 7:
            NewtonSolverParameters = {"snes_type": "newtonls", "snes_monitor": None, "snes_converged_reason": None, "snes_linesearch_type": "bt", "snes_max_it": 2000, "ksp_type": "gmres", "ksp_monitor": None, "ksp_converged_reason": None, "ksp_error_if_not_converged": True, "pc_type": "lu", "snes_divergence_tolerance": 1e10}

    elif NonLinearSolver in (2, 3):
        if MeshSelection in (1, 2, 3, 5, 6, 8):
            LinearSolverParameters = {
                "snes_type": "ksponly",
                "ksp_type": "preonly",
                "pc_type": "lu"
            }

        elif MeshSelection == 4:
            LinearSolverParameters = {
                "snes_type": "ksponly",
                "ksp_type": "preonly",
                "pc_type": "ilu"
            }

        elif MeshSelection == 7:
            LinearSolverParameters = {
                "snes_type": "ksponly",
                "ksp_type": "preonly",
                "pc_type": "lu"
            }

    else:
        raise ValueError(f"Unsupported NonLinearSolver: {NonLinearSolver}")

    return NewtonSolverParameters, LinearSolverParameters

if MeshSelection in (1, 2, 3, 4, 5, 6, 7, 8):
    F, F_0, a, L, a_0, L_0, h_mesh = VariationalForm(MeshSelection, mesh, GovEq, NonLinearSolver, StabilizationMethod, dt, Fields, Tests, EqParameters)

    output_dir = OutputDirectory(base_dir, MeshSelection, GovEq, NonLinearSolver, StabilizationMethod, MinSquareProblem, QRSwitch, StiffnessMatrixSwitch, InitialCondition, NormForPicard)

    simulation_name = SimulationName(MeshSelection, EqParameters, InletCondition, Max_inlet_u, Re, h_mesh, NonLinearSolver, beta, m, GovEq, dt, T)

    NewtonSolverParameters, LinearSolverParameters = ConfigureSolverParameters(MeshSelection, NonLinearSolver)

    vtk_name = f"Results_{simulation_name}.pvd"
    vtk_folder = os.path.join(output_dir, f"Results_{simulation_name}")
    os.makedirs(vtk_folder, exist_ok=True)
    vtk_path = os.path.join(vtk_folder, vtk_name)
        
    if CodeProtocol in (1, 2):
        vtk = VTKFile(vtk_path)
        
        log_file, LogPrint, log_path = SimulationLog(MeshSelection, GovEq, StabilizationMethod, InitialCondition, InletCondition, EqParameters, NonLinearSolver, beta, m, max_k, tol, stagnation_window, stagnation_tol, oscillation_window, oscillation_tol, dt, T, MinSquareProblem, QRSwitch, StiffnessMatrixSwitch, NormForPicard, Max_inlet_u, Re, h_mesh, vtk_folder, simulation_name)
        
        w = Auxiliary["w"]
        w_t = Auxiliary["w_t"]
        w_k = Auxiliary["w_k"]
        w_0 = Auxiliary["w_0"]

        u = Fields["current"]["u"]
        p = Fields["current"]["p"]
        h = Fields["current"]["h"]

        if MeshSelection in (1, 2, 3, 4, 5, 6):
            if InitialCondition == 1:
                w_0.assign(0)

            elif InitialCondition == 2:
                if MeshSelection == 4:
                    solve(F_0 == 0, w_0, bcs=bcs, nullspace=nullspace)

                else:
                    solve(F_0 == 0, w_0, bcs=bcs)

        elif MeshSelection == 7 and GovEq in (1, 4):
            if InitialCondition == 1:
                h_in, h_out = InletCondition[1]
                x = SpatialCoordinate(mesh)[0]
                x_min, x_max = mesh.coordinates.dat.data_ro[:, 0].min(), mesh.coordinates.dat.data_ro[:, 0].max()
                w_0.interpolate(h_in + (h_out - h_in)*(x - x_min)/(x_max - x_min))

            elif InitialCondition == 2:
                h_in, h_out = InletCondition[1]
                x = SpatialCoordinate(mesh)[0]
                x_min, x_max = mesh.coordinates.dat.data_ro.min(), mesh.coordinates.dat.data_ro.max()

                if h_in is None and h_out is None:
                    raise ValueError("InitialCondition = 2 requiere al menos una profundidad prescrita.")

                elif h_in is None or h_out is None:
                    w_0.interpolate(h_out if h_in is None else h_in)

                else:
                    w_0.interpolate(h_in + (h_out - h_in)*(x - x_min)/(x_max - x_min))

                solve(F_0 == 0, w_0, bcs=bcs, solver_parameters={"snes_monitor": None, "snes_converged_reason": None, "snes_linesearch_type": "bt", "snes_linesearch_monitor": None})

        elif MeshSelection in (7, 8) and GovEq in (2, 3, 5, 6):
                u_0 = w_0.sub(0)
                h_0 = w_0.sub(1)
                B, Q = EqParameters[1], EqParameters[2]
                condition, values = InletCondition
                inlet_value, outlet_value = values

                if condition not in (1, 2, 3, 4):
                    raise ValueError(f"InletCondition = {condition} no es válido para Saint-Venant.")

                if condition == 1:
                    inlet_variable, outlet_variable = "h", "h"
                elif condition == 2:
                    inlet_variable, outlet_variable = "u", "u"
                elif condition == 3:
                    inlet_variable, outlet_variable = "h", "u"
                else:
                    inlet_variable, outlet_variable = "u", "h"

                state = lambda value, variable: (value, Q/(B*value)) if variable == "h" else (Q/(B*value), value)

                if inlet_value is not None:
                    h_in, u_in = state(inlet_value, inlet_variable)

                if outlet_value is not None:
                    h_out, u_out = state(outlet_value, outlet_variable)

                x = SpatialCoordinate(mesh)[0]
                x_min, x_max = mesh.coordinates.dat.data_ro.min(), mesh.coordinates.dat.data_ro.max()

                if inlet_value is None and outlet_value is None:
                    raise ValueError("Se necesita al menos una condición de borde para construir la condición inicial.")

                if inlet_value is None:
                    h_in, u_in = h_out, u_out

                if outlet_value is None:
                    h_out, u_out = h_in, u_in

                if InitialCondition == 1 or inlet_value is None or outlet_value is None:
                    h_0.assign(h_in)
                    u_0.assign(u_in)

                elif InitialCondition == 2:
                    h_0.interpolate(h_in + (h_out - h_in)*(x - x_min)/(x_max - x_min))
                    u_0.interpolate(u_in + (u_out - u_in)*(x - x_min)/(x_max - x_min))

        w.assign(w_0)
        w_t.assign(w_0)

        if NonLinearSolver in (2, 3) and w_k is not None:
            w_k.assign(w_0)

        if MeshSelection in (1, 2, 3, 4, 5, 6):
            u_sol = Function(Spaces["V"], name="velocity")
            p_sol = Function(Spaces["Q"], name="pressure")
            u_sol.assign(w.sub(0))
            p_sol.assign(w.sub(1))

        elif MeshSelection == 7 and GovEq in (1, 4):
            h_sol = Function(Spaces["H"], name="depth")
            h_sol.assign(w)

        elif MeshSelection == 7 and GovEq in (2, 3, 5, 6):
            u_sol = Function(Spaces["V"], name="velocity")
            h_sol = Function(Spaces["H"], name="depth")
            u_sol.assign(w.sub(0))
            h_sol.assign(w.sub(1))

        elif MeshSelection == 8:
            u_sol = Function(Spaces["V"], name="velocity")
            h_sol = Function(Spaces["H"], name="depth")
            u_sol.assign(w.sub(0))
            h_sol.assign(w.sub(1))

        if MeshSelection in (1, 2, 3, 4, 5, 6):
            vtk.write(u_sol, p_sol, time=0.0)

        elif MeshSelection == 7 and GovEq in (1, 4):
            vtk.write(h_sol, time=0.0)

        else:
            vtk.write(h_sol, u_sol, time=0.0)

        if (MeshSelection in (1, 2, 3, 4, 5, 6) and GovEq in (2, 4)) or (MeshSelection == 7 and GovEq in (2, 3, 5, 6)) or (MeshSelection == 8 and GovEq in (2, 4)):
            num_steps = int(round(T / float(dt)))

            PicardIterations = []

            for step in range(1, num_steps + 1):
                t = step * float(dt)
                LogPrint(f"Solving t = {t:.3f}")

                try:
                    w, k_t, converged = EquationSolver(NonLinearSolver, max_k, tol, m, beta, F, a, L, bcs, Spaces, Tests, Trials, Auxiliary, NewtonSolverParameters, LinearSolverParameters, nullspace, LogPrint, stagnation_window, stagnation_tol, oscillation_window, oscillation_tol, NormForPicard, MinSquareProblem, QRSwitch, StiffnessMatrixSwitch)

                except Exception as e:
                    LogPrint(f"Error Solving t = {t:.3f}")
                    LogPrint(f"    {type(e).__name__}: {e}")
                    LogPrint("")
                    break

                if not converged:
                    LogPrint(f"Nonlinear solver didn't converge at t = {t:.3f}")
                    LogPrint("")
                    break

                if NonLinearSolver in (2, 3):
                    PicardIterations.append(k_t)

                if MeshSelection in (1, 2, 3, 4, 5, 6):
                    u_sol.assign(w.sub(0))
                    p_sol.assign(w.sub(1))
                    vtk.write(u_sol, p_sol, time=t)

                elif MeshSelection == 7:
                    u_sol.assign(w.sub(0))
                    h_sol.assign(w.sub(1))
                    vtk.write(h_sol, u_sol, time=t)

                elif MeshSelection == 8:
                    u_sol.assign(w.sub(0))
                    h_sol.assign(w.sub(1))
                    vtk.write(h_sol, u_sol, time=t)

                w_t.assign(w)

        else:
            w, k_t, converged = EquationSolver(NonLinearSolver, max_k, tol, m, beta, F, a, L, bcs, Spaces, Tests, Trials, Auxiliary, NewtonSolverParameters, LinearSolverParameters, nullspace, LogPrint, stagnation_window, stagnation_tol, oscillation_window, oscillation_tol, NormForPicard, MinSquareProblem, QRSwitch, StiffnessMatrixSwitch)

            if not converged:
                LogPrint("Nonlinear solver didn't converge.")

            else:
                if MeshSelection in (1, 2, 3, 4, 5, 6):
                    u_sol.assign(w.sub(0))
                    p_sol.assign(w.sub(1))
                    vtk.write(u_sol, p_sol, time=0.0)

                elif MeshSelection == 7 and GovEq in (1, 4):
                    h_sol.assign(w)
                    vtk.write(h_sol, time=0.0)

                else:
                    u_sol.assign(w.sub(0))
                    h_sol.assign(w.sub(1))
                    vtk.write(h_sol, u_sol, time=0.0)

if (((MeshSelection in (1, 2, 3, 4, 5, 6) and GovEq in (2, 4)) or (MeshSelection == 7 and GovEq in (2, 3, 5, 6)) or (MeshSelection == 8 and GovEq in (2, 4))) and NonLinearSolver in (2, 3) and CodeProtocol in (1, 2) and PicardIterations):
    mean_iterations = np.mean(PicardIterations)
    std_iterations = np.std(PicardIterations)

    LogPrint("")

    if NonLinearSolver == 2:
        LogPrint("Picard Iteration Statistics")

    elif NonLinearSolver == 3:
        LogPrint("Picard + Anderson Acceleration Iteration Statistics")

    LogPrint(f"Number of time steps = {len(PicardIterations)}")
    LogPrint(f"Mean iterations = {mean_iterations:.4f}")
    LogPrint(f"Standard deviation = {std_iterations:.4f}")
    LogPrint(f"Minimum iterations = {min(PicardIterations)}")
    LogPrint(f"Maximum iterations = {max(PicardIterations)}")

    print("")
    print(f"Log file = {log_path} \n")
    print(f"Results file = {vtk_path} \n")

    log_file.close()

def ConfigureCamera(view, MeshSelection):
    CameraZoom = {1: 1.8, 2: 1.8, 3: 1.8, 4: 1.2, 5: 1.8, 6: 1.8, 7: 1.2, 8: 1.2}
    camera_zoom = CameraZoom[MeshSelection]

    view.Update()
    view.ResetCamera()
    view.Update()

    camera = view.GetActiveCamera()
    camera.ParallelProjection = 1
    camera.Zoom(camera_zoom)

    view.OrientationAxesVisibility = 0
    view.CenterAxesVisibility = 0
    view.Update()
    view.StillRender()

def CreateMP4FromPVD(pvd, view, output_dir, dt_animation, MeshSelection, animation_name="animation.mp4"):
    output_dir = Path(output_dir)

    animation = GetAnimationScene()
    animation.UpdateAnimationUsingDataTimeSteps()

    timestep_values = list(pvd.TimestepValues)
    is_steady = len(timestep_values) == 1

    if not timestep_values:
        timestep_values = [0.0]

    print(f"    Timesteps: {len(timestep_values)}")
    print(f"    dt: {dt_animation}")
    print(f"    FPS: {1 / float(dt_animation):.6g}")

    if MeshSelection in (1, 2, 3, 4, 5, 6):
        ConfigureCamera(view, MeshSelection)
        render_view = view
        
    
    elif MeshSelection == 7:
        pvd.UpdatePipeline()

        render_view = view

        bounds = pvd.GetDataInformation().GetBounds()

        x_min, x_max = bounds[0], bounds[1]
        y_mid = 0.5*(bounds[2] + bounds[3])
        z_mid = 0.5*(bounds[4] + bounds[5])

        L = x_max - x_min

        mesh_representation = Show(pvd, render_view)
        mesh_representation.Representation = "Wireframe"
        mesh_representation.LineWidth = 2.0
        mesh_representation.DiffuseColor = [0.25, 0.25, 0.25]

        plot_line = PlotOverLine(Input=pvd)
        plot_line.Point1 = [x_min, y_mid, z_mid]
        plot_line.Point2 = [x_max, y_mid, z_mid]
        plot_line.Resolution = 500

        plot_line.UpdatePipeline()

        h_min_global = float("inf")
        h_max_global = float("-inf")

        for timestep in timestep_values:
            plot_line.UpdatePipeline(timestep)
            depth_info = plot_line.GetPointDataInformation().GetArray("depth")

            if depth_info is None:
                raise ValueError("PlotOverLine no contiene el campo POINTS: depth.")

            h_min_t, h_max_t = depth_info.GetRange()

            h_min_global = min(h_min_global, h_min_t)
            h_max_global = max(h_max_global, h_max_t)

        # Restaurar el primer instante
        plot_line.UpdatePipeline(timestep_values[0])

        print(f"    Depth global minimum = {h_min_global:.8g} m")
        print(f"    Depth global maximum = {h_max_global:.8g} m")

        profile_scale = 0.22*L/max(abs(h_max_global), 1e-12)
        profile_offset = 0.04*L

        warp = WarpByScalar(Input=plot_line)
        warp.Scalars = ["POINTS", "depth"]
        warp.Normal = [0.0, 0.0, 1.0]
        warp.UseNormal = 1
        warp.ScaleFactor = profile_scale

        transform = Transform(Input=warp)
        transform.Transform.Translate = [0.0, 0.0, profile_offset]

        tube = Tube(Input=transform)
        tube.Radius = 0.001*L
        tube.NumberofSides = 16

        profile_representation = Show(tube, render_view)
        profile_representation.Representation = "Surface"

        ColorBy(profile_representation, ("POINTS", "depth"))
        profile_representation.SetScalarBarVisibility(render_view, True)

        lut = GetColorTransferFunction("depth")
        scalar_bar = GetScalarBar(lut, render_view)
        lut.RescaleTransferFunction(h_min_global, h_max_global)

        scalar_bar.Title = "Water Depth"
        scalar_bar.ComponentTitle = ""
        scalar_bar.BackgroundColor = [1.0, 1.0, 1.0, 1.0]
        scalar_bar.TitleColor = [0.0, 0.0, 0.0]
        scalar_bar.LabelColor = [0.0, 0.0, 0.0]
        scalar_bar.DrawBackground = 1
        scalar_bar.Orientation = "Horizontal"
        scalar_bar.WindowLocation = "Any Location"
        scalar_bar.Position = [0.35, 0.035]
        scalar_bar.ScalarBarLength = 0.30
        scalar_bar.Title = "Water Depth"
        scalar_bar.ComponentTitle = ""
        scalar_bar.TitleColor = [0.0, 0.0, 0.0]
        scalar_bar.LabelColor = [0.0, 0.0, 0.0]
        scalar_bar.BackgroundColor = [1.0, 1.0, 1.0, 1.0]
        scalar_bar.DrawBackground = 1

        tube.UpdatePipeline()

        original_bounds = pvd.GetDataInformation().GetBounds()
        profile_bounds = tube.GetDataInformation().GetBounds()

        x_min_view = min(original_bounds[0], profile_bounds[0])
        x_max_view = max(original_bounds[1], profile_bounds[1])
        y_min_view = min(original_bounds[2], profile_bounds[2])
        y_max_view = max(original_bounds[3], profile_bounds[3])
        z_min_view = min(original_bounds[4], profile_bounds[4])
        z_max_view = max(original_bounds[5], profile_bounds[5])

        x_center = 0.5*(x_min_view + x_max_view)
        y_center = 0.5*(y_min_view + y_max_view)
        z_center = 0.5*(z_min_view + z_max_view)

        x_span = max(x_max_view - x_min_view, 1e-12)
        z_span = max(z_max_view - z_min_view, 1e-12)

        # Relación de aspecto de la ventana
        width, height = render_view.ViewSize
        aspect = width/height

        width, height = render_view.ViewSize
        aspect = width/max(height, 1)

        render_view.CameraParallelProjection = 1
        render_view.CameraFocalPoint = [x_center, y_center, z_center]
        render_view.CameraPosition = [x_center, y_center - 2*L, z_center]
        render_view.CameraViewUp = [0.0, 0.0, 1.0]

        # Escala vertical de la cámara
        camera_scale = 0.65*max(z_span, x_span/aspect)

        render_view.CameraParallelScale = camera_scale

        render_view.OrientationAxesVisibility = 0
        render_view.CenterAxesVisibility = 0

        render_view.Update()
        render_view.StillRender()

    elif MeshSelection == 8:
        warp = WarpByScalar(Input=pvd)
        warp.Scalars = ["POINTS", "depth"]
        warp.ScaleFactor = 1.0

        render_view = view

        Hide(pvd, render_view)

        warp_representation = Show(warp, render_view)
        warp_representation.Representation = "Surface"

        ColorBy(warp_representation, ("POINTS", "depth"))
        warp_representation.RescaleTransferFunctionToDataRange(True, False)
        warp_representation.SetScalarBarVisibility(render_view, True)

        render_view.Update()
        render_view.ResetCamera()
        render_view.Update()

        camera = render_view.GetActiveCamera()
        camera.ParallelProjection = 1
        camera.Zoom(1.2)

        render_view.OrientationAxesVisibility = 0
        render_view.CenterAxesVisibility = 0
        render_view.StillRender()

    else:
        raise ValueError(f"MeshSelection = {MeshSelection} no tiene una visualización implementada.")

    if is_steady:
        animation.AnimationTime = timestep_values[0]

        render_view.Update()
        render_view.StillRender()

        output_path = output_dir / Path(animation_name).with_suffix(".png").name
        SaveScreenshot(str(output_path), render_view)

        print(f"    Steady image = {output_path}")
        return output_path

    frames_dir = output_dir / "_animation_frames"
    frames_dir.mkdir(exist_ok=True)

    for i, timestep in enumerate(timestep_values):
        animation.AnimationTime = timestep

        render_view.Update()
        render_view.StillRender()

        frame_path = frames_dir / f"frame_{i:06d}.png"
        SaveScreenshot(str(frame_path), render_view)

        if (i + 1) % 100 == 0 or i == 0 or i == len(timestep_values) - 1:
            print(f"    Frame {i + 1}/{len(timestep_values)}")

    output_path = output_dir / animation_name
    fps = 1 / float(dt_animation)

    command = ["ffmpeg", "-y", "-framerate", str(fps), "-i", str(frames_dir / "frame_%06d.png"), "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", "-movflags", "+faststart", str(output_path)]

    subprocess.run(command, check=True)

    for frame in frames_dir.glob("*.png"):
        frame.unlink()

    frames_dir.rmdir()

    return output_path

if CodeProtocol in (2, 3) and ((MeshSelection in (1, 2, 3, 4, 5, 6) and GovEq in (2, 4))) or (MeshSelection == 7 and GovEq in (1, 2, 3, 4, 5, 6)) or (MeshSelection == 8 and GovEq in (2, 4)):
    from paraview.simple import *

    pvd_path = Path(vtk_path)
    animation_dir = pvd_path.parent

    pvd = PVDReader(FileName=str(pvd_path))
    pvd.UpdatePipeline()

    view = CreateView("RenderView")
    view.UseColorPaletteForBackground = 0
    view.Background = [1.0, 1.0, 1.0]
    view.Background2 = [1.0, 1.0, 1.0]

    AnimationResolution = {1: [1920, 1080],
                           2: [1920, 1080],
                           3: [1920, 1080],
                           4: [1080, 1200],
                           5: [1920, 1080],
                           6: [1920, 1080],
                           7: [1920, 1080],
                           8: [1920, 1080]}

    view.ViewSize = AnimationResolution[MeshSelection]

    if MeshSelection in (1, 2, 3, 4, 5, 6):
        display = Show(pvd, view)
        ColorBy(display, ("POINTS", "velocity", "Magnitude"))
        ScalarTitle = "Velocity Magnitude"
        ScalarName = "velocity"

    elif MeshSelection == 8:
        display = Show(pvd, view)
        ColorBy(display, ("POINTS", "depth"))
        ScalarTitle = "Water Depth"
        ScalarName = "depth"

    else:
        display = None

    if display is not None:
        display.RescaleTransferFunctionToDataRange(True, False)

        lut = GetColorTransferFunction(ScalarName)
        scalar_bar = GetScalarBar(lut, view)

        scalar_bar.Visibility = 1
        scalar_bar.Title = ScalarTitle
        scalar_bar.ComponentTitle = ""
        scalar_bar.Orientation = "Horizontal"
        scalar_bar.WindowLocation = "Lower Center"
        scalar_bar.ScalarBarLength = 0.70
        scalar_bar.ScalarBarThickness = 18
        scalar_bar.TitleFontSize = 20
        scalar_bar.LabelFontSize = 16
        scalar_bar.TitleColor = [0.0, 0.0, 0.0]
        scalar_bar.LabelColor = [0.0, 0.0, 0.0]

    view.Update()

    output_path = CreateMP4FromPVD(pvd, view, animation_dir, float(dt), MeshSelection)

    print(f"Animation file = {output_path}")
    print("")

if CodeProtocol == 4:
    from paraview.simple import *

    search_dir = Path(base_dir)
    pvd_files = sorted(search_dir.rglob("*.pvd"))

    print(f"PVD encontrados: {len(pvd_files)}")
    print("")

    generated = 0
    skipped = 0
    failed = 0

    AnimationResolution = {1: [1920, 1080],
                           2: [1920, 1080],
                           3: [1920, 1080],
                           4: [1080, 1200],
                           5: [1920, 1080],
                           6: [1920, 1080],
                           7: [1920, 1080],
                           8: [1920, 1080]}

    for pvd_path in pvd_files:
        case_type = next((p.name.lower() for p in pvd_path.parents if "steady" in p.name.lower() or "unsteady" in p.name.lower()), None)

        if case_type is None:
            print(f"Skipped {pvd_path}")
            print("       No se pudo determinar si el caso es Steady o Unsteady.")
            print("")
            skipped += 1
            continue

        if "steady" in case_type and "unsteady" not in case_type:
            print(f"Skipped Steady case {pvd_path}")
            print("")
            skipped += 1
            continue

        animation_path = pvd_path.parent / "animation.mp4"

        if animation_path.exists():
            print(f"Skipped pre-existing animation {pvd_path}")
            print("")
            skipped += 1
            continue

        print(f"Generating {pvd_path}")

        pvd = None
        view = None

        try:
            pvd = PVDReader(FileName=str(pvd_path))
            pvd.UpdatePipeline()

            timestep_values = list(pvd.TimestepValues)

            if len(timestep_values) < 2:
                raise RuntimeError("Unsteady PVD doesn't contain enough timesteps")

            dt_animation = timestep_values[1] - timestep_values[0]

            if dt_animation <= 0:
                raise RuntimeError("Invalid animation timestep interval")

            print(f"    dt = {dt_animation}")
            print(f"    FPS = {1.0 / dt_animation}")
            print(f"    Timesteps = {len(timestep_values)}")

            mesh_path = next((p for p in pvd_path.parents if any(name in p.name.lower() for name in ["lid driven cavity",
                                                                                                     "von karman",
                                                                                                     "canal",
                                                                                                     "rectangular channel 1d",
                                                                                                     "rectangular channel 2d",
                                                                                                     "channel 1d",
                                                                                                     "channel 2d",
                                                                                                     "rectangular",
                                                                                                     "backwardfacing step"])), None)

            if mesh_path is None:
                raise RuntimeError(f"Couldn't determine mesh for {pvd_path}")

            case_name = mesh_path.name.lower()

            if "rectangular channel 1d" in case_name or "channel 1d" in case_name:
                MeshSelection = 7

            elif "rectangular channel 2d" in case_name or "channel 2d" in case_name:
                MeshSelection = 8

            elif "von karman" in case_name:
                MeshSelection = 1

            elif "canal" in case_name:
                MeshSelection = 2

            elif "lid driven cavity" in case_name:
                MeshSelection = 4

            elif "backwardfacing step 2d + obstacle" in case_name:
                MeshSelection = 6

            elif "backwardfacing step 2d" in case_name:
                MeshSelection = 5

            elif "rectangular" in case_name:
                MeshSelection = 3

            else:
                raise RuntimeError(f"Couldn't determine mesh for {case_name}")

            view = CreateView("RenderView")
            view.ViewSize = AnimationResolution[MeshSelection]

            view.UseColorPaletteForBackground = 0
            view.Background = [1.0, 1.0, 1.0]
            view.Background2 = [1.0, 1.0, 1.0]

            if MeshSelection in (1, 2, 3, 4, 5, 6):
                display = Show(pvd, view)
                ColorBy(display, ("POINTS", "velocity", "Magnitude"))
                ScalarTitle = "Velocity Magnitude"
                ScalarName = "velocity"

            elif MeshSelection == 8:
                display = Show(pvd, view)
                ColorBy(display, ("POINTS", "depth"))
                ScalarTitle = "Water Depth"
                ScalarName = "depth"

            else:
                display = None

            if display is not None:
                display.RescaleTransferFunctionToDataRange(True, False)

                lut = GetColorTransferFunction(ScalarName)
                scalar_bar = GetScalarBar(lut, view)

                scalar_bar.Visibility = 1
                scalar_bar.Title = ScalarTitle
                scalar_bar.ComponentTitle = ""
                scalar_bar.Orientation = "Horizontal"
                scalar_bar.WindowLocation = "Lower Center"
                scalar_bar.ScalarBarLength = 0.70
                scalar_bar.ScalarBarThickness = 18
                scalar_bar.TitleFontSize = 20
                scalar_bar.LabelFontSize = 16
                scalar_bar.TitleColor = [0.0, 0.0, 0.0]
                scalar_bar.LabelColor = [0.0, 0.0, 0.0]

            view.Update()

            output_path = CreateMP4FromPVD(pvd, view, pvd_path.parent, float(dt_animation), MeshSelection)

            print(f"    Resolution: {view.ViewSize[0]}x{view.ViewSize[1]}")
            print("")

            generated += 1

            Delete(pvd)
            Delete(view)

        except Exception as e:
            print(f"Couldn't generate {pvd_path}")
            print(f"    {type(e).__name__}: {e}")
            print("")

            if pvd is not None:
                Delete(pvd)

            if view is not None:
                Delete(view)

            failed += 1

    print("Animation batch finished")
    print(f"    PVD found: {len(pvd_files)}")
    print(f"    Generated: {generated}")
    print(f"    Skipped: {skipped}")
    print(f"    Failed: {failed}")

# pyright: reportUndefinedVariable=false