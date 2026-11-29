# Working Principle – AC and DC Optimization

## 1. Introduction

The AC and DC Optimization system compares alternating
current (AC) and direct current (DC) power distribution
methods to identify the more efficient option for
different electrical loads.

## 2. Working Principle

1. The system receives electrical load parameters such
   as power, voltage, resistance and efficiency.

2. It calculates the input power required for the AC
   distribution system.

3. It calculates the input power required for the DC
   distribution system.

4. Transmission losses are calculated using the
   I²R power loss equation.

5. Conversion efficiency and power factor are
   considered in the calculations.

6. The algorithm compares the total source power
   required by both systems.

7. The system selects the option with lower source
   power for each load.

8. Finally, it displays power losses, selected
   distribution system and estimated savings.

## 3. Mathematical Equations

### AC System

Transmitted Power:

P_ac = P_load / η_ac

AC Current:

I_ac = P_ac / (V_ac × PF)

AC Line Loss:

P_loss_ac = I_ac² × R_ac

### DC System

Transmitted Power:

P_dc = P_load / η_dc

DC Current:

I_dc = P_dc / V_dc

DC Line Loss:

P_loss_dc = I_dc² × R_dc

### Total Source Power

P_source = P_transmitted + P_line_loss

### Optimization

The system compares:

P_source_ac and P_source_dc

The lower source power indicates the more efficient
option under the specified model assumptions.

## 4. Output

The system displays:

- AC source power
- DC source power
- AC transmission losses
- DC transmission losses
- Selected power distribution system
- Estimated power savings

## 5. Conclusion

The AC and DC Optimization system provides a
basic computational method for comparing electrical
distribution alternatives and understanding energy
efficiency and power losses.
