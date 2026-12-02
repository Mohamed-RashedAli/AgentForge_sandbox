import { useState } from "react";
import Signup from "./Signup";
import SignIn from "./SignIn";

export default function App() {
  const [page, setPage] = useState("signin");

  return (
    <>{page === "signin" ? <SignIn onSwitch={() => setPage("signup")} /> : <Signup onSwitch={() => setPage("signin")} />}</>
  );
}
