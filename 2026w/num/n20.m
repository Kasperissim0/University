% Test 1: system from exercise 18, answer known by hand
matrix   = [1 3 4; 0 -3 -6; 0 0 -6];
vector   = [1; -1; 11/3];
expected = [-11/9; 14/9; -11/18];

solution = backsub(matrix, vector)
disp(norm(solution - expected)) % distance to hand result

% Test 2: compare with Octave's built-in solver "\"
builtin = matrix \ vector;
disp(norm(solution - builtin)) % should be ~0 (tiny rounding differences are fine)

% Test 3: residual check, plug the solution back in
disp(norm(matrix * solution - vector))

% Test 4: random system of larger size
size       = 50;
matrix     = triu(rand(size)) + size * eye(size); % triu keeps upper triangle only,
                                                  % adding size*I keeps diagonal far from 0
vector     = rand(size, 1);
solution   = backsub(matrix, vector);
disp(norm(matrix * solution - vector))            % residual, should be ~1e-14 or smaller

% Test 5: singular matrix must raise the error
singular = [1 2; 0 0];                % zero on diagonal -> no unique solution
try
  backsub(singular, [1; 1]);
  disp('FAIL: no error was raised')
catch caughtError
  disp(caughtError.message)
end
