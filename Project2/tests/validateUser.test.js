const validateUserRequest = require("../middleware/validateUser");

const runValidation = (body) => {
  const req = { body };
  const res = {
    status: jest.fn(),
    json: jest.fn(),
  };
  const next = jest.fn();

  res.status.mockReturnValue(res);
  validateUserRequest(req, res, next);

  return { res, next };
};

describe("validateUserRequest", () => {
  test("continues for a valid name and email", () => {
    const { res, next } = runValidation({
      name: "Ada Lovelace",
      email: "ada@example.com",
    });

    expect(next).toHaveBeenCalledTimes(1);
    expect(res.status).not.toHaveBeenCalled();
  });

  test("rejects a missing request body", () => {
    const { res, next } = runValidation(undefined);

    expect(res.status).toHaveBeenCalledWith(400);
    expect(res.json).toHaveBeenCalledWith({
      error: "Request body is required",
    });
    expect(next).not.toHaveBeenCalled();
  });

  test("rejects an invalid email address", () => {
    const { res, next } = runValidation({
      name: "Ada Lovelace",
      email: "not-an-email",
    });

    expect(res.status).toHaveBeenCalledWith(400);
    expect(res.json).toHaveBeenCalledWith({
      error: "Invalid email format",
    });
    expect(next).not.toHaveBeenCalled();
  });
});
