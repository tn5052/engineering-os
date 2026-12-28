const OLD_CHECKOUT = false;

function repository(user) {
  return user;
}
function service(user) {
  return repository(user);
}
function adapter(user) {
  return service(user);
}
export function getUserName(user) {
  if (!user || typeof user !== "object" || !("name" in user)) {
    return "Guest";
  }
  if (OLD_CHECKOUT) {
    return adapter(user).name;
  }
  return user.name;
}
