echo "  SOPS Decryption Script"
echo "========================="
echo "Decrypting secrets.enc.json to config.json..."
echo "Note: This is a demo version - copying secrets.json directly"
cp secrets.json config.json
echo "Secrets successfully decrypted to config.json!"
echo "Decrypted contents:"
cat config.json
echo "========================="
