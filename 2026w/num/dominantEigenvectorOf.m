function eigenvector = dominantEigenvectorOf(
  matrix,
  errorTolerance = 1e-10,
  iterations = 1000
 )
  eigenvector = [];

  # reject invalid entries
  [rows, columns] = size(matrix);
  if (rows != columns) error("Matrix must be square."); endif

  # create x_0 and normalize it
  current = rand(columns, 1);
  if (norm(current) == 0) current = ones(columns, 1); endif
  current = current / norm(current);
  previousNorm = 0;

  for i = 1 : iterations
    next = matrix * current; # compute x_i
    currentNorm = norm(next); if (currentNorm == 0) return; endif
    next = next / currentNorm; # normalize

    directionChange = min(
      norm(next - current),
      norm(next + current)
     ); # if progress is marginal, exit
    if (
      abs(currentNorm - previousNorm) < errorTolerance &&
      directionChange < errorTolerance
    )
      eigenvector = next;
      return;
    endif

    current = next;
    previousNorm = currentNorm;
  endfor

endfunction
