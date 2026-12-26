import java.io.IOException;
import java.nio.charset.StandardCharsets;
import okhttp3.Credentials;
import okhttp3.MediaType;
import okhttp3.OkHttpClient;
import okhttp3.Request;
import okhttp3.RequestBody;
import okhttp3.Response;

OkHttpClient client = new OkHttpClient();

String credential = Credentials.basic("username", "password");

RequestBody requestBody = RequestBody.create(("{\n        \"hostname\": \"agent02.example.com\",\n        \"agent_config_state\": \"Enabled\",\n        \"resources\": [\"Java\",\"Linux\"],\n        \"environments\": [\"Dev\"]\n        }").getBytes(StandardCharsets.UTF_8), MediaType.parse("application/json"));

Request request = new Request.Builder()
    .url("http://localhost:28139/go/api/agents/adb9540a-b954-4571-9d9b-2f330739d4da")
    .patch(requestBody)
    .header("Accept", "application/vnd.go.cd.v4+json")
    .header("Content-Type", "application/json")
    .header("Authorization", credential)
    .build();

try (Response response = client.newCall(request).execute()) {
    if (!response.isSuccessful()) throw new IOException("Unexpected code " + response);
    response.body().string();
}

