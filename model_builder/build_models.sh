
commit="90b4a331dcca1d6eac69c1bead952fddcc5852e0"

# Download the model files
curl -sL https://github.com/sunspec/models/archive/$commit.tar.gz | tar -xz --strip=1 "models-$commit/json"

mkdir sunspec

./model_builder.py json/model_1.json > sunspec/model1.py
./model_builder.py json/model_101.json > sunspec/model101.py
./model_builder.py json/model_102.json > sunspec/model102.py
./model_builder.py json/model_103.json > sunspec/model103.py
./model_builder.py json/model_201.json > sunspec/model201.py
./model_builder.py json/model_202.json > sunspec/model202.py
./model_builder.py json/model_203.json > sunspec/model203.py
./model_builder.py json/model_204.json > sunspec/model204.py
./model_builder.py json/model_701.json > sunspec/model701.py
./model_builder.py json/model_702.json > sunspec/model702.py
./model_builder.py json/model_703.json > sunspec/model703.py
./model_builder.py json/model_704.json > sunspec/model704.py
./model_builder.py json/model_705.json > sunspec/model705.py
./model_builder.py json/model_706.json > sunspec/model706.py
./model_builder.py json/model_707.json > sunspec/model707.py
./model_builder.py json/model_708.json > sunspec/model708.py
./model_builder.py json/model_709.json > sunspec/model709.py
./model_builder.py json/model_710.json > sunspec/model710.py
./model_builder.py json/model_711.json > sunspec/model711.py
./model_builder.py json/model_712.json > sunspec/model712.py
./model_builder.py json/model_713.json > sunspec/model713.py
