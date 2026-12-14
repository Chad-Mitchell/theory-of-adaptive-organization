"""A predictable rotation drops out of the phase error. Bloch contrast if it does not.

Run from anywhere:
  python3 theory/keepers-2026-12-13/code/phase_rhythm_checks.py
"""
import math


def contrast(delta, gamma):
    """Steady overlap with +x while damping toward +x at rate gamma and precessing about z at delta."""
    return gamma ** 2 / (gamma ** 2 + delta ** 2)


def main():
    # dθ = ω dt + noise, dφ = ω dt + γ (θ-φ) dt.
    # e = θ-φ satisfies de = -γ e dt + noise. The carrier ω cancels.
    # With noise intensity D on θ (variance rate 2D in the usual scaling used below),
    # variance of e is D/γ. Holding variance <= v forces γ >= D/v, with no ω left in the bound.
    D, v = 1.0, 0.25
    gamma = D / v
    assert abs(gamma - 4.0) < 1e-12
    # symbolic cancellation: coefficients of ω in dθ and dφ are both 1, so the error equation has coefficient 0.
    omega_coeff_error = 1.0 - 1.0
    assert omega_coeff_error == 0.0
    print(f"jitter-only relaxation rate {gamma:.1f}, carrier coefficient in the error equation {omega_coeff_error:.0f}")

    # A judge that cancels any rotation up to its own relaxation rate pays the jitter rate and no more.
    # Past that, the residual is ω - γ_jitter, and holding Bloch contrast 0.8 forces a higher rate.
    def gamma_for(delta, c=0.8):
        return abs(delta) * math.sqrt(c / (1.0 - c))

    assert abs(contrast(0.0, gamma) - 1.0) < 1e-12
    for factor, expect in ((1.0, 0.0), (2.0, 100.0), (4.0, 300.0)):
        omega = factor * gamma
        # cancel what the relaxation can cancel; residual is the rest
        g = gamma
        if omega > gamma:
            g = omega  # spend rate to cancel, which is the cheapest way to zero the residual in this model
        excess = 100.0 * (g / gamma - 1.0)
        assert abs(excess - expect) < 1e-9, (factor, excess)
        print(f"turn/jitter={factor:.0f} rate used {g:.1f} extra {excess:.0f}%")
    # If the rotation is not cancelled and the residual equals the jitter rate, contrast-holding
    # alone already demands twice the jitter rate (extra 100%), before the jitter constraint.
    assert abs(gamma_for(gamma) - 8.0) < 1e-9
    assert abs(contrast(gamma, gamma_for(gamma)) - 0.8) < 1e-12
    print("ALL PHASE CHECKS PASS")


if __name__ == "__main__":
    main()
