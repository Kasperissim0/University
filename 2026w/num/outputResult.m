function outputResult(matrix)
  result = dominantEigenvectorOf(matrix);

  if (!isempty(result))
    if (isAnEigenvector(matrix, result))
         status = "indeed";
    else status = "not"; endif

    disp(result);
    fprintf("is %s an eigenvector of the matrix\n", status);

  else
    fprintf("couldn't find the dominant eigenvector for: \n");
   endif

   disp(matrix);
   fprintf("\n");
endfunction
