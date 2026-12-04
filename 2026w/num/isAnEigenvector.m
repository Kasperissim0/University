function verdict = isAnEigenvector(matrix, vector)
  errorTolerance = 1e-8; # for rounding errors
  verdict = false;

  # verify arguments
  [rows, columns] = size(matrix);
  elements = numel(vector);
  vector = vector(:);
  if (rows != columns || columns != elements || !elements)
    return;
  endif

  # get largest entry to minimize rounding errors
  [_, index] = max(abs(vector));
  if (abs(vector(index)) <= errorTolerance) return; endif

  scaled = matrix * vector; # calculate Av
  lambda = scaled(index) / vector(index); # calculate ratio
  relativeTolerance = errorTolerance * max(1, norm(scaled));

  # make sure it is consitent for all entries
  if (any(abs(scaled - lambda * vector) > relativeTolerance))
    return;
  endif

  verdict = true;
endfunction
