function solution = backsub(matrix, vector)
  unknowns  = length(vector);
  vector    = vector(:);         % convert to column vector
  diagonals = abs(diag(matrix)); % none may be 0, since we divide by them
  tolerance = unknowns * eps * max(diagonals); % w. machine precision

  % reject invalid matrices
  if any(diagonals <= tolerance)
    error('Matrix passed is singular (zero on diagonal) - no unique solution');
  end

  % reserve for solution
  solution = zeros(unknowns, 1);

  % iterate from last -> first row
  for row = unknowns : -1 : 1
    computed      = matrix(row, row + 1 : unknowns) * solution(row + 1 : unknowns);
    solution(row) = (vector(row) - computed) / matrix(row, row);
  end
end
