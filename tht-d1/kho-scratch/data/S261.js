makeLesson("S261", {
  "scripts": [
    [
      0,
      [
        "flag"
      ],
      [
        "go",
        -30,
        40
      ],
      [
        "say",
        "Kéo đèn"
      ]
    ],
    [
      0,
      [
        "click"
      ],
      [
        "go",
        10,
        40
      ],
      [
        "either",
        [
          "<",
          [
            "math",
            "abs",
            [
              "-",
              [
                "pos"
              ],
              20
            ]
          ],
          25
        ],
        [
          [
            "wear",
            "Hai"
          ],
          [
            "say",
            "Trong vùng"
          ]
        ],
        [
          [
            "say",
            "Ngoài vòng"
          ]
        ]
      ]
    ],
    [
      1,
      [
        "flag"
      ]
    ],
    [
      2,
      [
        "flag"
      ]
    ]
  ],
  "vars": [],
  "lists": {},
  "bugs": [
    {
      "path": [
        1,
        2
      ],
      "kind": "variable",
      "wrong": [
        "go",
        50,
        40
      ]
    }
  ],
  "count": 1,
  "tests": {
    "x": 10,
    "y": 40,
    "startX": -30,
    "wear": 2,
    "say": "Trong vùng"
  },
  "hint": "Kéo ra ngoài vòng:Đổi điểm tới từ x 10 thành x 50.",
  "positions": [
    [
      -30,
      40
    ],
    [
      20,
      90
    ],
    [
      20,
      40
    ]
  ],
  "upright": true,
  "sizes": [
    36,
    36,
    150
  ],
  "layers": [
    3,
    2,
    1
  ],
  "round": {
    "mode": "click",
    "target": 0,
    "taps": 2,
    "guide": "Bấm Đèn. Đèn về điểm xuất phát rồi tới điểm trên đường ngang của mốc. Nếu khoảng cách tới tâm mốc còn dưới 25 thì viền đổi và báo trong vùng. Bấm lần hai vẫn đứng tại điểm đó.",
    "call": "Viền sáng đổi khi bạn đi vào",
    "alt": 4
  }
});
