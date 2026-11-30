// Configuració pública de Firebase (aquests valors NO són secrets:
// la seguretat la donen les regles de firestore.rules).
// Si apiKey és buit, l'app funciona en MODE DEMO amb dades locals del navegador.
self.FB_CONFIG = {
  apiKey: "",
  authDomain: "",
  projectId: "",
  storageBucket: "",
  messagingSenderId: "",
  appId: ""
};
// Clau pública VAPID de Cloud Messaging (Firebase > Configuració > Cloud Messaging > Web Push)
self.FB_VAPID = "";
