const {
  createUserRecord,
  deleteUserRecord,
  findUserById,
  updateUserRecord,
} = require("../utils/userStore");

describe("userStore", () => {
  test("creates, updates, finds, and deletes a user", () => {
    const user = createUserRecord(
      "Jest Test User",
      "jest-test@example.com"
    );

    expect(findUserById(user.id)).toEqual(user);

    const updatedUser = updateUserRecord(
      user.id,
      "Updated Test User",
      "updated-test@example.com"
    );

    expect(updatedUser).toEqual({
      id: user.id,
      name: "Updated Test User",
      email: "updated-test@example.com",
    });
    expect(deleteUserRecord(user.id)).toEqual(updatedUser);
    expect(findUserById(user.id)).toBeUndefined();
  });

  test("returns null when updating or deleting an unknown user", () => {
    expect(updateUserRecord(-1, "Missing", "missing@example.com")).toBeNull();
    expect(deleteUserRecord(-1)).toBeNull();
  });
});
