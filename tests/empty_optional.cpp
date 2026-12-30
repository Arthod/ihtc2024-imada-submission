#include <cassert>
#include <random>
#include "move_generator.h"

int main(int argc, char **argv) {
    assert(argc == 3);
    std::mt19937 gen(123);
    const Problem p = Problem::from_textio(argv[1], gen);
    auto sd = SolutionData::random_initial_solution(p, gen);
    Solution s(p, sd);
    MoveGeneratorSetPatient moves(p, gen);
    int omitted = 0;
    for (int i = 0; i < p.patients.size(); ++i) {
        s.distr_patient = std::uniform_int_distribution<int>(i, i);
        if (!p.patient_allowed_value_idxs_list[i].empty()) {
            assert(sd.patients_scheduled.count(i));
            assert(moves.next(s));
            continue;
        }
        assert(!p.patients[i].mandatory);
        assert(!sd.patients_scheduled.count(i));
        assert(sd.patient_admission_days[i] == -1 && sd.patient_room_ids[i] == -1);
        assert(sd.patient_operating_theaters[i] == -1);
        assert(!moves.next(s));
        ++omitted;
    }
    assert(omitted == 1);
    const int weight = p.weights.at("unscheduled_optional");
    EvalElemSoftConstraints penalty(p, 0, 0, 0, weight, 0, 0, 0, 0);
    assert(penalty.get_objective(sd, false) == weight);
    sd.write_to_file(argv[2]);
}
