export default function SignUp() {
  return (
    <form>
      <h2>Sign Up</h2>
      <label>
        Email:
        <input type="email" name="email" required />
      </label>
      <br />
      <label>
        Password:
        <input type="password" name="password" required />
      </label>
      <br />
      <button type="submit">Create Account</button>
    </form>
  );
}