# parse data
data   = dlmread("height.csv");
time   = data(:, 1);
height = data(:, 2);

# Build Vandermonde matrix
computed = [ones(length(time), 1), time, time.^2];
# Solve normal equations
solution = (computed' * computed) \ (computed' * height);

# unpack solution from position equation (physics): f(t) = h_0 + v_0*t - 1/2*g*t^2
startHeight      = solution(1);
startVelocity    = solution(2);
curveModifier    = solution(3);
estimatedGravAcc = -2 * curveModifier; # = ~1.64. is closest to the Moon (1.62 m/s^2)

fprintf("h0        = %.6f\n", startHeight);
fprintf("v0        = %.6f\n", startVelocity);
fprintf("curvature = %.6f\n", curveModifier);
fprintf("g         = %.6f m/s^2\n", estimatedGravAcc);

# plot variables
timeAxis   = linspace(min(time), max(time), 400)'; # 400 for curve smoothness
evaluated  = startHeight + startVelocity * timeAxis + curveModifier * (timeAxis.^2);

# draw
figure;
grid on;
hold on; # allow multiple graphs
scatter(time, height, 15, "filled");
plot(timeAxis, evaluated, "r", "linewidth", 2);

# add metadata
xlabel("Time"); ylabel("Height");
legend(
  "Measurements",
   sprintf("Quadratic Fit (g = %.2f m/s^2)", estimatedGravAcc),
   "location", "northeast"
);
